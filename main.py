"""Daily Solana Research Formula - make.fun entry.

Writes one workflow-formula text (1-600 chars) to /output/entry.txt.
Runs offline, stdlib only. Grader: python3 -P -s /bot/main.py
"""

import os
from pathlib import Path

ENTRY = (
    "DAILY SOLANA RESEARCH LOOP - runs 07:00 UTC via cron. "
    "1) PULL: CoinGecko (price, 24h volume), Helius RPC (tx, whales), "
    "Birdeye (DEX pairs, liquidity), Santiment (social volume). "
    "2) SCORE: GPT-4o-mini ranks movers by 24h change, volume vs 7d median, whale-tx count; "
    "flag only if move >5% AND volume >2x median. "
    "3) ALERT: Telegram bot posts flagged coins; dedupe by mint+signal 24h, "
    "cap 5/day, quiet 02:00-06:00 UTC. "
    "4) LOG every run to SQLite; on 429 back off 60s, retry 3x, then page via Telegram and skip the day, "
    "never alert on stale data; dead feed skipped and logged. Cost ~$0.30/day."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
