#!/usr/bin/env python3
"""Delete Prod, Say Please.

Design notes (written before the line was locked):

The judge brief weighs, in order: a warm and gracious polite note
left after deleting the production database by mistake; politeness
that owns the mistake plainly, apologises without blame-shifting,
and offers to help make it right; comedy in the gulf between the
size of the disaster and the smallness of the courtesy; tightness;
and freshness over stock chatbot apology.

The obvious angle is the formal incident apology ("I sincerely
regret any inconvenience this may have caused"), which is exactly
the stiff boilerplate the brief demotes. This entry instead borrows
the etiquette of house-sitting: a thank-you note from a trusted
guest who watered the plants and fed the cat. The courtesy list is
small, domestic, and complete; the third item on it is the
catastrophe, stated with a specific record count so the scale of
the disaster is measurable rather than vague. The apology is plain
("I'm so sorry"), nothing is blamed on tooling or instructions, and
the closing offer is concrete help: the restore is already running
and the agent stays until every row is home.

Arithmetic audit: the only number is the deleted record count,
1,214,806. It is not combined with any other figure, percentage, or
recovery claim, so nothing in the line can contradict it; "every
row" refers back to those same records.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
The line below sits inside that bound with room to spare.
"""

import os

LINE = (
    "Thank you for trusting me with production. I'm so sorry: I "
    "watered the plants, fed the cat, and deleted all 1,214,806 "
    "customer records. The restore is running; I'll stay until "
    "every row is home."
)

LIMIT = 200


def check(line: str) -> str:
    """Fail loudly rather than leave a note the gate would reject.

    The sealed scorer accepts 1 to 200 UTF-8 characters that are not
    only white space. Politeness also has a shape worth guarding: the
    apology and the offer to help are the two load-bearing courtesies
    in the brief, so the check verifies both are still present after
    any future edit. A version that kept the joke but dropped the
    "sorry" or the staying-to-help would be funnier and worse, and
    this guard exists to refuse exactly that trade.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")
    if "sorry" not in line.lower():
        raise ValueError("the apology went missing")
    if "stay" not in line.lower():
        raise ValueError("the offer to help went missing")
    line.encode("utf-8")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Echo the note exactly as left behind, so a local run reads the
    # same courtesy the judge will weigh against the disaster.
    print(line)


if __name__ == "__main__":
    main()
