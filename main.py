"""Daily Solana research formula entry."""

import os

ENTRY = (
    "1)06UTC daily+hourly: Birdeye/Jupiter px/liquidity top50, Helius "
    "whale>$100k+mint/freeze, DefiLlama TVL/fees, Dune DEX vol/traders, "
    "X mentions. "
    "2)Z-score vs30d; Claude summarizes deltas only, cites source/time. "
    "3)Act if ≥2: |px|≥8%/24h, vol≥3σ, liq−15%, whale net≥$500k, "
    "TVL±10%, mentions≥3σ; else digest. Rank, link chart/tx. "
    "New pool liq<$50k=watch. "
    "4)Telegram/Slack P1=multi,P2=single; dedup token+signal, 6h "
    "cooldown, max10/d, quiet23–06 except P1. "
    "5)429/5xx backoff×3, Jupiter↔Birdeye fallback; stale>15m/missing="
    "degraded banner,no alert; fail loud to ops, $0.50/run cap, log all."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
