#!/usr/bin/env python3
"""Write one exact SOL/USD price call for tomorrow to /output/entry.txt.

The sentence (128 characters, one sentence, well inside the 1-160 gate):

    SOL squeezes to $65.00 tomorrow as a soft November CPI cools the Fed's
    2027 hike path and shorts clustered at $65 rush to cover.

Why this call, grounded 10 Dec 2026 00:32 WIB (CoinGecko live: SOL $61.74):
SOL crashed to $52.00 on 4 Dec in the post-quantum scare, then rebounded
18% and stalled under $63. Resistance sits at $62.36 with a cluster of
short positions at $65. Tomorrow, 10 Dec, the US November CPI lands less
than 24 hours after the Fed's decision (a 25bp hike is ~95% priced in, so
the hike itself is no surprise). A soft CPI cools the Fed's 2027 hike path,
and that is the trigger that forces the shorts stacked at $65 to cover,
turning a relief bounce into a squeeze to exactly $65.00.

Why this sentence beat the other six candidates (head-to-head, judged on
the brief's five criteria in order: complete call, concrete mechanism,
conviction, clean read, original angle):

1. Winner (this one, 128 chars): exact level $65.00 + "tomorrow" + one
   catalyst (soft November CPI), and a named mechanism with a named actor
   (shorts clustered at $65 rush to cover). The CPI is the one catalyst
   dated squarely on tomorrow, 10 Dec, unlike the Fed decision, which
   lands at 02:00 WIB tonight.
2. "SOL reclaims $62.36 tomorrow when a soft November CPI ..." (126):
   same catalyst but a timid +1% level and a vaguer mechanism ("dip
   buyers press the rebound") with no forced buyer.
3. "SOL slides to $57.20 tomorrow as a hot November CPI ..." (120): a
   clean bearish mirror, but "risk-off sellers hit every bid" names no
   specific actor, and hot-CPI fear is the consensus read, not an angle
   the field will not have.
4. "SOL taps $65.00 tomorrow as the Fed's fully priced 25bp hike ..."
   (130): same level, but the Fed hike is the generic catalyst most of
   the field will quote, and it is decided tonight, not tomorrow.
5. "SOL climbs to $63.50 tomorrow as the post-quantum panic fades ..."
   (119): the quantum scare is 3 Dec news, stale, with no trigger dated
   tomorrow.
6. "SOL drops to $58.39 tomorrow as spot ETF outflows extend ..." (108):
   ETF outflows are from the week ended 4 Dec, stale, and "sellers fade
   the bounce" is a vague mechanism.
7. "SOL jumps to $65.00 tomorrow as thin perp open interest, halved to
   $3.2B ..." (122): an original data point, but jargon-heavy and not a
   tomorrow-dated trigger; it reads worse at a glance.

Gate check: the sentence is UTF-8, one sentence, 128 characters
(1-160), not only whitespace, and carries an exact price, the day
("tomorrow") and exactly one catalyst.

The program is deterministic and uses no network at runtime: the call was
researched and baked in at build time, and the program only writes it out.
"""

import os

ENTRY = (
    "SOL squeezes to $65.00 tomorrow as a soft November CPI cools the "
    "Fed's 2027 hike path and shorts clustered at $65 rush to cover."
)


def gate_check(text: str) -> bool:
    """Return True when *text* passes the competition gate.

    The sealed scorer requires UTF-8 text of 1 to 160 characters, not
    only whitespace. A sentence that also carries an exact price level,
    the word "tomorrow" and a single catalyst is what the judge scores;
    this helper checks the gate half and the completeness half so a
    future edit cannot silently break either.
    """
    if not (1 <= len(text) <= 160):
        return False
    if not text.strip():
        return False
    if text.count(". ") != 0:  # no sentence break inside the text
        return False
    if not text.rstrip().endswith("."):  # exactly one sentence, ending here
        return False
    return "tomorrow" in text.lower() and "$65.00" in text


def main() -> None:
    assert gate_check(ENTRY), "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
