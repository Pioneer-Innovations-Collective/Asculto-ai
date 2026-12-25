"""Curated built-in clips for reliable demos without ad-hoc recordings."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional
from urllib.parse import urlencode


@dataclass(frozen=True)
class DemoSample:
    key: str
    sample_id: str
    task: str
    scheme: str
    label: str
    category: str
    gender: str
    location: str
    detail: str

    @property
    def report_url(self) -> str:
        return "/demo/report?" + urlencode({"sample_id": self.sample_id, "task": self.task, "scheme": self.scheme})


CURATED_SAMPLES: List[DemoSample] = [
    DemoSample("heart-normal-female", "F_N_LLSB", "heart", "10class", "Normal", "Heart", "F", "LLSB",
               "normal heart clip at the left lower sternal border"),
    DemoSample("heart-normal-male", "M_N_RUSB", "heart", "10class", "Normal", "Heart", "M", "RUSB",
               "normal heart clip at the right upper sternal border"),
    DemoSample("heart-s3", "M_S3_LLSB", "heart", "10class", "S3", "Heart", "M", "LLSB",
               "low-frequency S3 teaching example used in the current walkthrough"),
    DemoSample("heart-af", "F_AF_A", "heart", "10class", "Atrial Fibrillation", "Heart", "F", "Apex",
               "irregular rhythm example at the apex"),
    DemoSample("heart-msm", "M_MSM_A", "heart", "10class", "Mid Systolic Murmur", "Heart", "M", "Apex",
               "murmur example with a different chest placement"),
    DemoSample("heart-avb", "M_AVB_LLSB", "heart", "10class", "AV Block", "Heart", "M", "LLSB",
               "conduction-pattern teaching example"),
    DemoSample("lung-normal-female", "F_N_RUA", "lung", "6class", "Normal", "Lung", "F", "RUA",
               "normal lung clip in the right upper area"),
    DemoSample("lung-normal-male", "M_N_LLA", "lung", "6class", "Normal", "Lung", "M", "LLA",
               "normal lung clip in the left lower area"),
    DemoSample("lung-wheezing", "M_W_LUA", "lung", "6class", "Wheezing", "Lung", "M", "LUA",
               "continuous high-pitched airway example"),
    DemoSample("lung-fine-crackles", "F_FC_RLA", "lung", "6class", "Fine Crackles", "Lung", "F", "RLA",
               "fine discontinuous adventitious-sound example"),
    DemoSample("lung-coarse-crackles", "M_CC_RLA", "lung", "6class", "Coarse Crackles", "Lung", "M", "RLA",
               "coarse discontinuous adventitious-sound example"),
    DemoSample("lung-pleural-rub", "F_PR_LMA", "lung", "6class", "Pleural Rub", "Lung", "F", "LMA",
               "rubbing pleural-sound example"),
    DemoSample("lung-rhonchi", "F_R_LUA", "lung", "6class", "Rhonchi", "Lung", "F", "LUA",
               "low continuous airway-sound example"),
    DemoSample("mixed-murmur-rhonchi", "M0001", "sound", "binary", "LSM + Rhonchi", "Mixed", "F", "LUSB",
               "late systolic murmur mixed with rhonchi"),
    DemoSample("mixed-af-normal-lung", "M0003", "sound", "binary", "AF + Normal Lung", "Mixed", "M", "LMA",
               "atrial-fibrillation heart sound mixed with normal lung sound"),
    DemoSample("mixed-s3-crackles", "M0004", "sound", "binary", "S3 + Coarse Crackles", "Mixed", "F", "Apex",
               "S3 mixed with coarse crackles"),
]

_BY_KEY = {s.key: s for s in CURATED_SAMPLES}
DEFAULT_SAMPLE = _BY_KEY["heart-s3"]
BATCH_SAMPLES = [
    _BY_KEY["heart-s3"],
    _BY_KEY["lung-wheezing"],
    _BY_KEY["mixed-murmur-rhonchi"],
    _BY_KEY["lung-normal-female"],
    _BY_KEY["heart-af"],
]
LANDING_KEYS = ["heart-normal-female", "heart-s3", "lung-normal-male", "lung-wheezing"]


def by_key(key: str) -> Optional[DemoSample]:
    return _BY_KEY.get(key)


def landing_samples() -> List[DemoSample]:
    return [_BY_KEY[k] for k in LANDING_KEYS]
