"""Loads .env and config/local.yaml and merges them into a single Settings object.

Environment variables take precedence over config/local.yaml, so secrets
(e.g. DISCORD_WEBHOOK_URL) can be overridden without editing the yaml file.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "config" / "local.yaml"
DEFAULT_ENV_PATH = PROJECT_ROOT / ".env"


@dataclass
class Product:
    name: str
    retailer: str
    sku: str | None
    variant_id: str | None
    target_price_max: float


@dataclass
class TargetSettings:
    polling_interval_seconds: int
    store_id: str | None = None
    zip: str | None = None


@dataclass
class PokemonCenterSettings:
    polling_interval_seconds: int


@dataclass
class NotificationSettings:
    discord_webhook_url: str | None = None


@dataclass
class Settings:
    products: list[Product] = field(default_factory=list)
    target: TargetSettings | None = None
    pokemon_center: PokemonCenterSettings | None = None
    notifications: NotificationSettings = field(default_factory=NotificationSettings)


def _load_yaml_config(config_path: Path) -> dict:
    if not config_path.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}. "
            "Copy config/config.example.yaml to config/local.yaml and fill it in."
        )
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_settings(
    config_path: Path = DEFAULT_CONFIG_PATH,
    env_path: Path = DEFAULT_ENV_PATH,
) -> Settings:
    """Load .env and config/local.yaml, merge them, and return a Settings object.

    Environment variables override the corresponding yaml values wherever both
    are present (used for secrets like the Discord webhook URL).
    """
    load_dotenv(dotenv_path=env_path, override=False)

    raw = _load_yaml_config(config_path)

    products = [
        Product(
            name=p["name"],
            retailer=p["retailer"],
            sku=p.get("sku"),
            variant_id=p.get("variant_id"),
            target_price_max=p["target_price_max"],
        )
        for p in raw.get("products", [])
    ]

    retailers = raw.get("retailers", {})

    target_raw = retailers.get("target", {})
    target = TargetSettings(
        polling_interval_seconds=target_raw.get("polling_interval_seconds", 60),
        store_id=os.getenv("TARGET_STORE_ID") or target_raw.get("store_id"),
        zip=os.getenv("TARGET_ZIP") or target_raw.get("zip"),
    )

    pokemon_center_raw = retailers.get("pokemon_center", {})
    pokemon_center = PokemonCenterSettings(
        polling_interval_seconds=pokemon_center_raw.get("polling_interval_seconds", 90),
    )

    notifications_raw = raw.get("notifications", {})
    notifications = NotificationSettings(
        discord_webhook_url=os.getenv("DISCORD_WEBHOOK_URL")
        or notifications_raw.get("discord_webhook_url"),
    )

    return Settings(
        products=products,
        target=target,
        pokemon_center=pokemon_center,
        notifications=notifications,
    )
