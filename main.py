"""SOL Tomorrow entry.

Writes a single deterministic SOL/USD price call for 21:00 WIB
5 December 2026, plus a short thesis and invalidation level,
to /output/entry.txt.

The call is a fixed constant: no network access, no clock, no
randomness, so every run produces byte-identical output.

Price anchor (verified live via CoinGecko public API,
4 Dec 2026 17:04 WIB):
SOL $66.52, up 1.28% in 24h; BTC $50,449, down 5.65% in 24h
and down ~15% in two days from ~$59,500 (was $52,367 at 10:27 WIB
today, so the selloff is still accelerating).
The $64.00 target is a ~4% give-back of SOL's relative strength
as BTC's selloff drags the market, holding above $60 support,
with $68.50 as invalidation (a break above it would confirm
SOL has genuinely decoupled from BTC).
"""

import os
import stat

# Invalidation logic: $68.50 sits ~3% above today's $66.52 anchor.
# A break above it means SOL has genuinely decoupled from BTC's
# selloff, so the give-back thesis is wrong and the call fails.
CALL = (
    "SOL will trade at $64.00 at 21:00 WIB 5 Dec 2026. "
    "SOL is +1.3% at $66.52 while BTC crashed 15% in two days "
    "to $50,449 — that divergence won't last; BTC's selloff "
    "drags SOL ~4% lower, still above $60. "
    "Invalid if SOL breaks above $68.50."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
