"""Audit Key Vault secret and certificate expiration windows."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def audit_items(items: list[dict], warn_days: int) -> list[dict]:
    """Return secrets/certificates that are expired or expiring within warn_days."""
    now = datetime.now(timezone.utc)
    flagged: list[dict] = []
    for item in items:
        expires_at = datetime.fromisoformat(item["expires_utc"].replace("Z", "+00:00"))
        days_left = (expires_at - now).days
        if days_left <= warn_days:
            flagged.append({
                "vault": item["vault"],
                "name": item["name"],
                "days_left": days_left,
                "status": "EXPIRED" if days_left < 0 else "EXPIRING_SOON",
            })
    return flagged


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit secret and certificate expiry.")
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--warn-days", type=int, default=30)
    args = parser.parse_args()

    items = json.loads(args.inventory.read_text(encoding="utf-8"))
    flagged = audit_items(items, args.warn_days)
    for entry in flagged:
        print(f"[{entry['status']}] {entry['vault']}/{entry['name']} ({entry['days_left']}d)")

    return 2 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
