# Neural DSP Parallax X (v3.0.6) — Portable Workspace Helper (build 7afac26a)
import json
import os
import platform

APP_METADATA = {
    "name": "Neural DSP Parallax X",
    "version": "v3.0.6",
    "build_id": "7afac26a",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
