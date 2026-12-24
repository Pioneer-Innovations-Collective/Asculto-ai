#!/usr/bin/env python3
"""Seed a local demo account with real analyses of built-in HLS-CMDS samples.

This is for interface demonstrations only. The notes explicitly identify the
entries as controlled manikin recordings rather than a patient's history.
"""
from __future__ import annotations

import argparse
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from webapp.app import accounts, longitudinal, report  # noqa: E402

SAMPLES = [
    ("2026-12-01T08:00", "data/HLS-CMDS/HS/F_N_RC.wav", "RC", "baseline demonstration"),
    ("2026-12-01T08:10", "data/HLS-CMDS/HS/F_N_LC.wav", "LC", "same-day repeat demonstration"),
    ("2026-12-03T08:00", "data/HLS-CMDS/HS/M_N_LLSB.wav", "LLSB", "repeat demonstration"),
    ("2026-12-05T08:00", "data/HLS-CMDS/HS/F_S3_LLSB.wav", "LLSB", "S3 teaching-sample demonstration"),
    ("2026-12-07T08:00", "data/HLS-CMDS/HS/M_S3_LLSB.wav", "LLSB", "S3 teaching-sample demonstration"),
    ("2026-12-09T08:00", "data/HLS-CMDS/HS/F_N_A.wav", "A", "follow-up demonstration"),
    ("2026-12-11T08:00", "data/HLS-CMDS/LS/F_N_RUA.wav", "RUA", "respiratory baseline demonstration"),
    ("2026-12-13T08:00", "data/HLS-CMDS/LS/F_CC_LLA.wav", "LLA", "coarse-crackles teaching-sample demonstration"),
    ("2026-12-15T08:00", "data/HLS-CMDS/LS/M_N_LMA.wav", "LMA", "respiratory follow-up demonstration"),
    ("2026-12-17T08:00", "data/HLS-CMDS/LS/F_N_LLA.wav", "LLA", "same-site follow-up demonstration"),
]

NOTE_SUFFIX = " — HLS-CMDS manikin interface demo, not patient history"


def ensure_user(email: str, password: str) -> int:
    try:
        return accounts.create_user(email, password)
    except ValueError:
        user_id = accounts.authenticate(email, password)
        if user_id is None:
            raise SystemExit(f"Account {email} exists but the supplied password is incorrect")
        return user_id


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--email", default="demo@asculto.local")
    ap.add_argument("--password", default="demo-password-123")
    ap.add_argument("--replace", action="store_true", help="delete existing exams for the demo user first")
    args = ap.parse_args()

    user_id = ensure_user(args.email, args.password)
    if args.replace:
        with accounts._conn() as con:  # deterministic local demo seeding only
            con.execute("DELETE FROM exams WHERE user_id = ?", (user_id,))

    options = report.ReportOptions(
        heads=list(report.DEFAULT_HEADS), explanation="brief", figures="none",
        include_disclaimer=False, audio_playback=False, temporal=False, ai_narrative=False,
    )
    for recorded_at, rel_path, site, note in SAMPLES:
        path = os.path.join(REPO, rel_path)
        rep = report.analyze_file(path, options)
        exam = longitudinal.exam_from_report(rep)
        exam["recorded_at"] = recorded_at
        accounts.add_exam(user_id, recorded_at, site, note + NOTE_SUFFIX, rep["filename"], exam)
    print(f"Seeded {len(SAMPLES)} demo exams for {args.email} (user_id={user_id})")


if __name__ == "__main__":
    main()
