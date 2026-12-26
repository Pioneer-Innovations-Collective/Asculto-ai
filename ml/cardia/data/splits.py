"""Leakage-safe grouped, class-balanced K-fold splits.

Fold k uses CV fold k as test and fold (k+1) % K as validation; the rest is
training. With K < 3 the validation set is carved out of the non-test groups.
Recordings sharing a ``group`` (e.g. a mixed clip and its heart/lung sources)
always land in the same partition; this is asserted on every split.
"""
from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from typing import List, Optional

import numpy as np
import pandas as pd


SPLIT_FORMAT_VERSION = 2


@dataclass
class FoldSplit:
    fold: int
    train: List[str]
    val: List[str]
    test: List[str]
    format_version: int = SPLIT_FORMAT_VERSION


def _assert_disjoint(manifest: pd.DataFrame, sp: FoldSplit) -> None:
    g = manifest.set_index("sample_id")["group"].astype(str)
    parts = {p: set(g.loc[getattr(sp, p)]) for p in ("train", "val", "test")}
    for a, b in (("train", "val"), ("train", "test"), ("val", "test")):
        shared = parts[a] & parts[b]
        assert not shared, f"fold {sp.fold}: groups leak between {a} and {b}: {sorted(shared)[:5]}"
    ids = sp.train + sp.val + sp.test
    assert len(ids) == len(set(ids)) == len(manifest), f"fold {sp.fold}: split does not partition the manifest"


def _assert_class_coverage(manifest: pd.DataFrame, sp: FoldSplit) -> None:
    expected = set(manifest["target"].unique())
    labels = manifest.set_index("sample_id")["target"]
    for part in ("val", "test"):
        present = set(labels.loc[getattr(sp, part)].unique())
        missing = sorted(expected - present)
        assert not missing, f"fold {sp.fold}: classes missing from {part}: {missing}"


def _group_folds(manifest: pd.DataFrame, n_folds: int, seed: int) -> np.ndarray:
    """Assign groups to folds with deterministic local search.

    ``StratifiedGroupKFold`` only approximates class balance after grouping. On
    HLS-CMDS heart screening it can leave a test fold without any normal
    recording family, which makes per-fold balanced accuracy meaningless. This
    optimizer is outcome-blind: it uses only row counts, class counts, and
    group membership, never features or model results.
    """
    group_series = manifest["group"].astype(str)
    groups = np.array(sorted(group_series.unique()), dtype=object)
    n_classes = int(manifest["target"].max()) + 1
    row_counts = []
    class_counts = []
    for group in groups:
        sub = manifest.loc[group_series == group]
        row_counts.append(len(sub))
        class_counts.append(np.bincount(sub["target"].to_numpy(), minlength=n_classes).astype(float))
    row_counts = np.asarray(row_counts, dtype=float)
    class_counts = np.asarray(class_counts, dtype=float)

    target_rows = len(manifest) / n_folds
    target_classes = class_counts.sum(axis=0) / n_folds

    def cost(assign: np.ndarray) -> float:
        rows = np.zeros(n_folds)
        counts = np.zeros((n_folds, n_classes))
        for group_idx, fold in enumerate(assign):
            rows[fold] += row_counts[group_idx]
            counts[fold] += class_counts[group_idx]
        class_error = np.sum(((counts - target_classes) / (target_classes + 1.0)) ** 2)
        row_error = 0.2 * np.sum(((rows - target_rows) / target_rows) ** 2)
        missing_class = 100.0 * np.sum(counts == 0)
        return float(class_error + row_error + missing_class)

    rng = np.random.default_rng(seed)
    best_cost = np.inf
    best_assign = None
    for restart in range(12):
        order = np.arange(len(groups))
        rng.shuffle(order)
        assign = np.zeros(len(groups), dtype=int)
        for pos, group_idx in enumerate(order):
            assign[group_idx] = (pos + restart) % n_folds
        current = cost(assign)
        for _ in range(3000):
            group_idx = int(rng.integers(len(groups)))
            new_fold = int(rng.integers(n_folds))
            old_fold = assign[group_idx]
            if new_fold == old_fold:
                continue
            assign[group_idx] = new_fold
            candidate = cost(assign)
            if candidate <= current or rng.random() < 0.001:
                current = candidate
            else:
                assign[group_idx] = old_fold
        if current < best_cost:
            best_cost = current
            best_assign = assign.copy()

    fold_by_group = dict(zip(groups, best_assign))
    return group_series.map(fold_by_group).to_numpy()


def _carve_val(manifest: pd.DataFrame, idx: np.ndarray, seed: int, frac: float = 0.25) -> tuple:
    groups = np.array(sorted(manifest.iloc[idx]["group"].astype(str).unique()), dtype=object)
    rng = np.random.default_rng(seed)
    rng.shuffle(groups)
    val_groups = set(groups[: max(1, int(round(frac * len(groups))))])
    in_val = manifest.iloc[idx]["group"].astype(str).isin(val_groups).to_numpy()
    return idx[~in_val], idx[in_val]


def make_splits(manifest: pd.DataFrame, n_folds: int = 5, seed: int = 0, out_dir: Optional[str] = None,
                split_dir: Optional[str] = None) -> List[FoldSplit]:
    if n_folds < 2:
        raise ValueError("n_folds must be >= 2")
    m = manifest.reset_index(drop=True)
    fold_of = _group_folds(m, n_folds, seed)
    ids = m["sample_id"].astype(str).to_numpy()
    splits: List[FoldSplit] = []
    for k in range(n_folds):
        test_idx = np.where(fold_of == k)[0]
        if n_folds >= 3:
            v = (k + 1) % n_folds
            val_idx = np.where(fold_of == v)[0]
            train_idx = np.where((fold_of != k) & (fold_of != v))[0]
        else:
            train_idx, val_idx = _carve_val(m, np.where(fold_of != k)[0], seed + k)
        sp = FoldSplit(k, ids[train_idx].tolist(), ids[val_idx].tolist(), ids[test_idx].tolist())
        _assert_disjoint(m, sp)
        _assert_class_coverage(m, sp)
        splits.append(sp)
    if split_dir is None and out_dir is not None:
        split_dir = os.path.join(out_dir, "splits", f"n{n_folds}_s{seed}")
    if split_dir:
        save_splits(splits, split_dir)
    return splits


def splits_match(manifest: pd.DataFrame, splits: List[FoldSplit]) -> bool:
    """True if saved splits use the current splitter and remain group-disjoint."""
    try:
        for sp in splits:
            if sp.format_version != SPLIT_FORMAT_VERSION:
                return False
            _assert_disjoint(manifest.reset_index(drop=True), sp)
            _assert_class_coverage(manifest.reset_index(drop=True), sp)
    except (AssertionError, KeyError):
        return False
    return True


def save_splits(splits: List[FoldSplit], split_dir: str) -> None:
    os.makedirs(split_dir, exist_ok=True)
    for sp in splits:
        with open(os.path.join(split_dir, f"fold{sp.fold}.json"), "w") as f:
            json.dump(asdict(sp), f, indent=1)


def load_splits(split_dir: str, n_folds: int = 5) -> List[FoldSplit]:
    splits = []
    for k in range(n_folds):
        path = os.path.join(split_dir, f"fold{k}.json")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"missing split file {path}")
        with open(path) as f:
            d = json.load(f)
        splits.append(FoldSplit(
            int(d["fold"]), list(d["train"]), list(d["val"]), list(d["test"]), int(d.get("format_version", 0))
        ))
    return splits
