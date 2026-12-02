"""policylane — keep local-only data off the cloud lane."""
from __future__ import annotations

TAGS = {"local-only", "cloud-ok"}


def send(payload_tag: str, lane_tag: str) -> bool:
    if payload_tag not in TAGS or lane_tag not in TAGS:
        raise ValueError("tag must be local-only or cloud-ok")
    if payload_tag != lane_tag:
        raise PermissionError(f"{payload_tag} cannot use lane {lane_tag}")
    return True
