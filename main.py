#!/usr/bin/env python3
"""The First $1,000 Playbook — writes the plan to /output/entry.txt.

Stdlib only, no network, deterministic.
"""
import os

ENTRY = (
    "Sell packs of 5 AI-made ad images to Shopify pet-supply stores. "
    "Your agent finds 180 stores whose Instagram has not posted in 30 days, builds each a free sample ad from their product photos, and drafts a personal email naming their best-selling product. "
    "You send 30 a day. "
    "Price: $125 a pack, paid upfront through a Stripe payment link, delivered in 24 hours. "
    "Expect 15 replies and 9 buyers from 180 emails. "
    "9 x $125 = $1,125; Stripe takes 2.9% + $0.30 per sale ($35 total), leaving $1,090. "
    "Startup cost: $0, free AI tier and a free Stripe account. "
    "Days 1-2: research and send the first 60 emails. "
    "Days 3-4: first sales, deliver the same day. "
    "Days 5-7: send the last 120 and finish deliveries. "
    "Today: pick 10 pet stores on Instagram and have your agent build one sample ad for each."
)


def main():
    if not ENTRY.strip() or len(ENTRY) > 900:
        raise ValueError("ENTRY must be 1-900 non-whitespace chars")
    ENTRY.encode("utf-8")  # fail fast if the plan is not valid UTF-8
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
