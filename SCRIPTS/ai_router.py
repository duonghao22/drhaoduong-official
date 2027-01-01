#!/usr/bin/env python3
"""
ai_router.py — Bộ Não AI 0 Đồng Bất Tử (Xoay vòng Free Tier & Lưu Checkpoint)
Tác giả duy nhất: DRHAODUONG | Cổng thông tin: drhaoduong.com
Thứ tự xoay vòng: Gemini Free Pool -> Groq Free -> OpenRouter (:free) -> GitHub Models -> Offline Fallback
"""

import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

STATE_FILE = Path(__file__).resolve().parent.parent / "DATA" / "state_checkpoint.json"
RPM_COOLDOWN_SECONDS = 65


def load_providers() -> list[dict]:
    """Đọc khóa API từ biến môi trường (tuyệt đối không ghi cứng khóa bí mật vào mã nguồn)."""
    providers = []
    for idx, key in enumerate(
        [k.strip() for k in os.getenv("GEMINI_API_KEYS", "").split(",") if k.strip()], 1
    ):
        providers.append({"name": f"gemini_free_{idx}", "type": "gemini", "key": key})
    for idx, key in enumerate(
        [k.strip() for k in os.getenv("GROQ_API_KEYS", "").split(",") if k.strip()], 1
    ):
        providers.append({"name": f"groq_free_{idx}", "type": "groq", "key": key})
    for idx, key in enumerate(
        [k.strip() for k in os.getenv("OPENROUTER_API_KEYS", "").split(",") if k.strip()], 1
    ):
        providers.append({"name": f"openrouter_free_{idx}", "type": "openrouter", "key": key})
    if os.getenv("GITHUB_MODELS_TOKEN"):
        providers.append(
            {"name": "github_models", "type": "github_models", "key": os.getenv("GITHUB_MODELS_TOKEN")}
        )
    return providers


def load_checkpoint() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {
        "author": "DRHAODUONG",
        "last_reset_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "cooldowns": {},
        "completed_steps": [],
    }


def save_checkpoint(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def pick_available_provider(state: dict) -> dict | None:
    now = time.time()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if state.get("last_reset_date") != today:
        state["cooldowns"] = {}
        state["last_reset_date"] = today
        save_checkpoint(state)

    for p in load_providers():
        unlock_at = state.get("cooldowns", {}).get(p["name"], 0)
        if now >= unlock_at:
            return p
    return None


def mark_rpm_cooldown(state: dict, provider_name: str) -> None:
    state.setdefault("cooldowns", {})[provider_name] = time.time() + RPM_COOLDOWN_SECONDS
    save_checkpoint(state)


if __name__ == "__main__":
    st = load_checkpoint()
    active = pick_available_provider(st)
    print(
        json.dumps(
            {
                "author": "DRHAODUONG",
                "configured_providers": len(load_providers()),
                "active_provider": active["name"] if active else "OFFLINE_FALLBACK_READY",
                "checkpoint_file": str(STATE_FILE),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
