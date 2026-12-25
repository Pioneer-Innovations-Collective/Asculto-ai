"""Generate the spectrogram comparison figure for the SoutheastCon manuscript.

The figure is descriptive input visualization only; it is not model evidence.
Example IDs are public HLS-CMDS file names and carry no patient information.
"""
import argparse
import wave
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        rate = w.getframerate()
        channels = w.getnchannels()
        width = w.getsampwidth()
        frames = w.getnframes()
        raw = w.readframes(frames)
    if width != 2:
        raise ValueError(f"expected 16-bit PCM: {path}")
    x = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
    if channels > 1:
        x = x.reshape(-1, channels).mean(axis=1)
    peak = np.max(np.abs(x))
    if peak:
        x = x / peak
    return rate, x


def hz_to_mel(f):
    return 2595.0 * np.log10(1.0 + np.asarray(f) / 700.0)


def mel_to_hz(m):
    return 700.0 * (10.0 ** (np.asarray(m) / 2595.0) - 1.0)


def mel_filterbank(rate, n_fft=400, n_mels=64, fmin=20.0, fmax=1500.0):
    freqs = np.linspace(0, rate / 2, n_fft // 2 + 1)
    mels = np.linspace(hz_to_mel(fmin), hz_to_mel(fmax), n_mels + 2)
    points = mel_to_hz(mels)
    fb = np.zeros((n_mels, len(freqs)), dtype=np.float32)
    for i in range(n_mels):
        left, center, right = points[i : i + 3]
        up = (freqs - left) / max(center - left, 1e-9)
        down = (right - freqs) / max(right - center, 1e-9)
        fb[i] = np.maximum(0.0, np.minimum(up, down))
    return fb


def logmel(x, rate, fmin, fmax):
    n_fft, hop, n_mels = 400, 160, 64
    window = np.hanning(n_fft).astype(np.float32)
    usable = max(0, len(x) - n_fft)
    starts = np.arange(0, usable + 1, hop)
    frames = np.stack([x[s : s + n_fft] * window for s in starts])
    power = np.abs(np.fft.rfft(frames, axis=1)) ** 2
    fb = mel_filterbank(rate, n_fft=n_fft, n_mels=n_mels, fmin=fmin, fmax=fmax)
    mel = power @ fb.T
    out = 10.0 * np.log10(mel + 1e-10)
    times = (starts + n_fft / 2) / rate
    return times, out.T


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default="/home/ubuntu/kaggle-hls/hls/Dataset.v2")
    ap.add_argument("--out", default="spectrogram_comparison.png")
    args = ap.parse_args()
    root = Path(args.data_dir)
    panels = [
        ("Heart normal", root / "HS/HS/F_N_RC.wav", 20.0, 600.0),
        ("Heart systolic murmur", root / "HS/HS/F_MSM_A.wav", 20.0, 600.0),
        ("Lung normal", root / "LS/LS/M_N_RUA.wav", 60.0, 1500.0),
        ("Lung wheeze", root / "LS/LS/M_W_LUA.wav", 60.0, 1500.0),
    ]

    plt.rcParams.update({
        "font.size": 7.2,
        "axes.titlesize": 7.5,
        "axes.labelsize": 7.0,
        "xtick.labelsize": 6.3,
        "ytick.labelsize": 6.3,
    })
    panel_data = []
    for title, path, fmin, fmax in panels:
        rate, x = read_wav(path)
        t = np.arange(len(x)) / rate
        times, mel = logmel(x, rate, fmin, fmax)
        panel_data.append((title, t, x, times, mel, fmin, fmax))
    vmax = np.percentile(np.concatenate([mel.ravel() for _, _, _, _, mel, _, _ in panel_data]), 99.4)
    vmin = vmax - 55.0

    fig, axes = plt.subplots(2, 4, figsize=(7.05, 3.05), dpi=300, constrained_layout=True)
    for j, (title, t, x, times, mel, fmin, fmax) in enumerate(panel_data):
        axw, axm = axes[0, j], axes[1, j]
        axw.plot(t, x, color="#1f4e79", lw=0.45)
        axw.set_xlim(0, 15)
        axw.set_ylim(-1.05, 1.05)
        axw.set_title(title, pad=2.5)
        axw.set_xticks([0, 5, 10, 15])
        axw.set_yticks([-1, 0, 1])
        axw.grid(alpha=0.18, lw=0.35)
        if j == 0:
            axw.set_ylabel("normalized\namplitude")
        im = axm.imshow(
            mel,
            origin="lower",
            aspect="auto",
            extent=[times[0], times[-1], 0, mel.shape[0]],
            cmap="magma",
            vmin=vmin,
            vmax=vmax,
            interpolation="nearest",
        )
        axm.set_xlim(0, 15)
        axm.set_xticks([0, 5, 10, 15])
        axm.set_yticks([0, 32, 63])
        axm.set_xlabel("time (s)")
        if j == 0:
            axm.set_ylabel("mel bin")
        axm.text(
            0.02,
            0.92,
            f"{int(fmin)}–{int(fmax)} Hz analysis band",
            transform=axm.transAxes,
            ha="left",
            va="top",
            color="white",
            fontsize=6.1,
            bbox=dict(facecolor="black", alpha=0.42, edgecolor="none", pad=1.1),
        )
    cbar = fig.colorbar(im, ax=axes[1, -1], location="right", shrink=0.88, pad=0.012, aspect=22)
    cbar.set_label("log-mel power (dB, shared scale)", fontsize=6.5)
    cbar.ax.tick_params(labelsize=6.0)
    out = Path(args.out)
    fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
    print(out.resolve())


if __name__ == "__main__":
    main()
