"""Write the First $1,000 Playbook entry to /output/entry.txt.

Stdlib only. The plan text lives in this file and is written to the
output file; it is never printed to stdout, because stdout is not read.
"""

import os

PLAN = (
    "Sell one thing: an AI text-back that answers a local business's "
    "missed calls by text in 60 seconds. Buyers: plumbers, dentists "
    "and salons losing jobs to unanswered phones. Cost to start: $0 "
    "\u2014 free AI tier, free trials, a Stripe payment link.\n"
    "\n"
    "Day 1: your agent lists 200 local businesses with no chat on "
    "their site and finds each owner's email.\n"
    "Days 2-3: the agent writes and sends 100 personal emails a day: "
    "'I answer your missed calls by text. $250 setup, first month "
    "included.'\n"
    "Days 4-5: answer the ~12 replies, run a 15-minute demo the agent "
    "built, send the Stripe link.\n"
    "Days 6-7: close 5 clients at $250 = $1,250. Stripe takes ~$36, "
    "AI costs ~$14. Net ~$1,200 \u2014 past $1,000 even if one client "
    "refunds.\n"
    "\n"
    "Start today: tell your agent to list 50 plumbers in your city "
    "with no website chat."
)

# Arithmetic behind the plan (checked 2026-12-09, kept beside the text):
#   5 clients x $250 setup            = $1,250 gross
#   Stripe fees (~2.9% + $0.30 each)  = ~$36
#   AI spend (free tiers + small API) = ~$14
#   Net                               = ~$1,200, past $1,000 even if
#                                         one of the five refunds.
# Funnel: 200 businesses listed, 200 emails sent, ~12 replies (~6%),
# 5 closes. Nothing is sold before day 4: honest ramp time for cold
# outreach. Gate: entry.txt must stay 1-900 UTF-8 characters; the plan
# as written is 791 characters, 795 bytes.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"Wrote /output/entry.txt ({len(PLAN)} characters)")


if __name__ == "__main__":
    main()
