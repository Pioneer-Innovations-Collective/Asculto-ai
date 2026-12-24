# Asculto Training Runbook — Colab and local GPU

Operational guide for reproducing the current HLS-CMDS benchmark, training release candidates, and exporting serving artifacts. Educational/research use only; HLS-CMDS is manikin data and must not be presented as real-patient validation.

## Environment recommendation

**Use Google Colab for reproducible prototyping and sharing; use Bryan's local machine for sustained release training.** The local machine — two RTX 3060 GPUs, Ryzen 7 2700X, and 64 GB RAM — is sufficient for the current spectrogram CNN/temporal/Transformer tiers. The inputs are small log-mel images (`1×64×376`), so the workload is limited more by experiment orchestration than by model size.

Important execution detail: the current trainer is **single-GPU per process**. Do not expect one run to use both GPUs automatically. The practical dual-GPU split is:

- GPU 0: binary campaign (`sound`, `heart`, `lung` normal/abnormal/source heads)
- GPU 1: multiclass campaign (`heart` 10-class and `lung` 6-class heads)

Use separate terminals/tmux windows so the two output trees do not race.

## Data boundary

The notebook and commands below currently train on **HLS-CMDS only**. The external dataset review says it **is worth moving toward external datasets** for better data preparation, but not before license-aware acquisition and harmonization. The first adoption candidates are CirCor, SPRSound, HF_Lung_V1, KAUH chest-wall lung sounds, RespiratoryDatabase@TR, and PhysioNet/CinC 2016 for benchmarking/pretraining. ICBHI, MSCAD, HSDreport, CaReSound, ZCHSound, and BMD-HS remain blocked or deferred until access/license terms are resolved.

Before external data training, build a harmonized manifest with:

`subject_id`, `recording_id`, `source_dataset`, `body_location`, `device`, `filter/mode`, `sample_rate`, `labels`, `demographics`, `license`, and `split_group`.

Keep duplicate-aware splitting by subject/recording family and hold out datasets/sites for domain-shift evaluation. See [`docs/MultimodalAuscultationStrategy.md`](MultimodalAuscultationStrategy.md) and [`docs/DatasetLicenses.md`](DatasetLicenses.md).

## Google Colab quickstart

Open the operational notebook:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Pioneer-Innovations-Collective/Asculto-ai/blob/main/notebooks/colab_training.ipynb)

1. In Colab, choose **Runtime → Change runtime type → GPU**.
2. Run the cells in order. The default is a short smoke train, not a release campaign.
3. For a long Colab run, set `TRAINING_MODE="release_heads"` or `TRAINING_MODE="full_benchmark"` in the configuration cell. Colab has one visible GPU, so campaigns run sequentially in one notebook.
4. Download the artifact ZIP at the end. Colab storage is ephemeral.

Colab is useful for sharing a reproducible run, but local training is preferred for repeated experiments because there are no session-time or VM-reset constraints.

## Local setup

```bash
git clone https://github.com/Pioneer-Innovations-Collective/Asculto-ai.git
cd Asculto-ai
./setup.sh
```

`setup.sh` creates `.venv`, installs the pinned dependencies, downloads HLS-CMDS, writes `.env`, and verifies the expected manifest counts.

Verify CUDA before starting a long campaign:

```bash
.venv/bin/python - <<'PY'
import torch
print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count())
for i in range(torch.cuda.device_count()):
    print(i, torch.cuda.get_device_name(i), round(torch.cuda.get_device_properties(i).total_memory / 1e9, 1), "GB")
PY
```

If CUDA is false on the local machine, reinstall the PyTorch build recommended by the official PyTorch selector for the installed NVIDIA driver/CUDA toolchain, then rerun the check. RTX 3060 GPUs are Ampere cards and are sufficient for this workload once the CUDA-enabled torch build is visible.

Optional Weights & Biases: set `WANDB_API_KEY` if you want online experiment tracking. Without it, runs are offline/local.

## Dual-RTX-3060 release training

For a quick infrastructure check first:

```bash
cd /path/to/Asculto-ai/ml
../.venv/bin/python -m cardia.cli \
  --task heart --stage 2 --model resnet18 \
  --smoke --wandb-mode disabled \
  --out-dir "$PWD/runs/smoke"
```

### Minimum serving-head campaign

This is the recommended first release training because it trains exactly the five heads currently consumed by `cardia.export.onnx_serve`: three stage-2 ResNet18 binary/source heads plus two stage-4 Transformer typing heads.

Terminal/tmux window 1 — binary/source heads on GPU 0:

```bash
ROOT=/path/to/Asculto-ai
cd "$ROOT/ml"
for task in sound heart lung; do
  CUDA_VISIBLE_DEVICES=0 "$ROOT/.venv/bin/python" -m cardia.cli \
    --task "$task" --stage 2 --model resnet18 --all-folds \
    --wandb-mode disabled --out-dir "$ROOT/ml/runs"
done
```

Terminal/tmux window 2 — multiclass typing heads on GPU 1:

```bash
ROOT=/path/to/Asculto-ai
cd "$ROOT/ml"
CUDA_VISIBLE_DEVICES=1 "$ROOT/.venv/bin/python" -m cardia.cli \
  --task heart --stage 4 --model transformer --class-scheme 10class \
  --all-folds --wandb-mode disabled --out-dir "$ROOT/ml/runs/mc"
CUDA_VISIBLE_DEVICES=1 "$ROOT/.venv/bin/python" -m cardia.cli \
  --task lung --stage 4 --model transformer --class-scheme 6class \
  --all-folds --wandb-mode disabled --out-dir "$ROOT/ml/runs/mc"
```

The commands write to separate output roots:

- binary/source checkpoints and metrics: `ml/runs`
- multiclass checkpoints and metrics: `ml/runs/mc`

### Full benchmark campaign (optional)

Use this when the goal is to reproduce the full stage-gated architecture comparison, not merely produce the current serving heads. It trains many more models/folds and takes substantially longer.

GPU 0 binary/source benchmark:

```bash
cd /path/to/Asculto-ai/ml
CUDA_VISIBLE_DEVICES=0 ./scripts/run_sequential.sh
```

GPU 1 multiclass benchmark:

```bash
cd /path/to/Asculto-ai/ml
OUT="$PWD/runs/mc" CUDA_VISIBLE_DEVICES=1 ./scripts/run_multiclass.sh
```

## Export serving artifacts

After both campaigns finish, export and validate the served heads:

```bash
ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT/ml"
"$ROOT/.venv/bin/python" -m cardia.export.onnx_serve \
  --binary-out "$ROOT/ml/runs" \
  --mc-out "$ROOT/ml/runs/mc" \
  --out-dir "$ROOT/ml/runs/onnx_serve" \
  --quant-cnn fp16 \
  --quant-transformer dynamic
```

Do not pass the HLS-CMDS training corpus — or any parent directory containing it — as `--validate-clips`; because the release heads use all cross-validation folds, those WAVs are not independent validation evidence. If you have an independent WAV directory, append:

```bash
  --validate-clips /path/to/independent/wavs
```

Without `--validate-clips`, the exporter uses random tensors as a shape/conversion sanity check. That is useful, but it is not clinical or held-out agreement evidence.

Inspect `ml/runs/onnx_serve/onnx_manifest.json` before using the artifacts. The deployment rule is argmax agreement 1.0 and max probability deviation below 0.02 versus the torch ensemble. Do not ship a head whose agreement regresses on independent held-out clips.

## External data preparation sequence

1. **License gate first:** update `docs/DatasetLicenses.md` before any dataset trains, fine-tunes, or ships weights.
2. **Acquire/inventory:** start with CirCor, SPRSound, HF_Lung_V1, KAUH, RespiratoryDatabase@TR, and CinC 2016; keep restricted/unverified datasets out of commercial training.
3. **Harmonize:** write one manifest schema with placement, device/filter, demographics, labels, license, and split groups.
4. **Validate splitting:** keep subject/recording families together and evaluate dataset-held-out generalization.
5. **Train in tiers:** reproduce HLS-CMDS baseline → train/evaluate on license-clean external datasets → only then consider restricted partnership data.
6. **Keep claims bounded:** HLS-CMDS remains manikin/controlled data; external real-patient datasets improve diversity but still do not provide full clinician notes.
