# Config

## Setup

1. Copy the template to a local, gitignored file:

   ```bash
   cp config/config.example.yaml config/local.yaml
   ```

2. Edit `config/local.yaml`:
   - Add each product you want tracked under `products`. For Target items,
     set `sku` to the item's TCIN; for Pokemon Center items, set
     `variant_id` instead and leave `sku` as `null`.
   - Set `target_price_max` to the highest price you're willing to pay —
     you won't be notified above this.
   - Fill in `retailers.target.store_id` and `retailers.target.zip` with
     your local store number and zip code.
   - Adjust `polling_interval_seconds` per retailer if you want to poll
     more or less frequently. Be reasonable here — aggressive polling
     intervals increase the chance of getting rate-limited or blocked.

3. Leave `notifications.discord_webhook_url` as-is in `local.yaml` and
   instead set the real webhook URL via the `DISCORD_WEBHOOK_URL`
   environment variable (see `.env.example`). Secrets should live in `.env`,
   not in YAML config, so they never accidentally get committed.

## Files

- `config.example.yaml` — checked into git, documents the schema with
  placeholder values.
- `local.yaml` — your real config, gitignored (matches `config/local_*.yaml`
  in `.gitignore`). Never commit this file.
