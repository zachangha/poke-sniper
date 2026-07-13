# poke-sniper

A Python bot that monitors Target and Pokemon Center for Pokemon TCG product
restocks and price changes, and sends notifications when tracked products
become available or hit a target price.

## Purpose

Pokemon TCG products (booster boxes, elite trainer boxes, special
collections) sell out quickly online and restocks are unpredictable.
poke-sniper watches product pages/APIs on Target and Pokemon Center and
pushes a notification (currently Discord webhook) as soon as a tracked item
is in stock and under your configured price ceiling, so you don't have to
manually refresh pages.

## Current Scope (Phase 0 — Scaffolding)

This repository is currently in **Phase 0**: project scaffolding only.

- No retailer API integration yet
- No stock-checking logic yet
- No purchasing / checkout automation of any kind yet

Phase 0 sets up the project skeleton — config schema, environment/secret
handling, logging, dependencies — so later phases can focus purely on
retailer integration and notification logic.

## Planned Architecture (high level)

```
src/
  config.py      # loads .env + config/local.yaml into a single settings object
  logger.py       # shared logging setup (console + rotating file handler)
  retailers/       # (future) per-retailer stock-checking clients (Target, Pokemon Center)
  notifiers/        # (future) notification backends (Discord webhook, etc.)
  main.py         # (future) polling loop entry point
config/
  config.example.yaml  # tracked products, retailer settings, notification settings
  local.yaml            # your real config, gitignored
logs/
  bot.log         # rotating log file, gitignored
```

Products, polling intervals, store/zip info, and price limits will live in
`config/local.yaml`. Secrets (webhook URLs, etc.) live in `.env`. The two are
merged at runtime into a single settings object used throughout the app.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy the environment template and fill in real values:

   ```bash
   cp .env.example .env
   ```

4. Copy the config template and fill in tracked products/retailer settings:

   ```bash
   cp config/config.example.yaml config/local.yaml
   ```

   See `config/README.md` for details on each field.

## Logging

Logging is set up in `src/logger.py`: console output at `INFO` level and a
rotating file handler writing full `DEBUG`-level logs to `logs/bot.log`
(gitignored). Example usage:

```python
from src.logger import get_logger

logger = get_logger(__name__)
logger.info("Bot starting up")
logger.debug("Polling Target SKU 12345678")
```

## Disclaimer

This project is intended for personal, low-volume use and is designed to
respect retailer Terms of Service. It intentionally does **not** implement:

- Proxy rotation or IP obfuscation
- CAPTCHA bypassing/solving
- Multi-account scaling or credential farming

It is a personal monitoring/notification tool, not a scalping or
ToS-evasion tool.
