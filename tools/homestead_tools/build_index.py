"""Build tools/data/cards_index.json from the card files, so search_cards starts fast.

Run (from the repo folder):   python tools/homestead_tools/build_index.py
Env HOMESTEAD_CARDS / HOMESTEAD_TOOLDATA / HOMESTEAD_CARDS_INDEX change the folders.
Re-run after adding or editing cards. If you forget, the server still re-reads
any card whose file changed, so results are never stale, only a little slower.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.dirname(HERE) not in sys.path:
    sys.path.insert(0, os.path.dirname(HERE))

from homestead_tools import cards  # noqa: E402


def main():
    data = cards.build_index()
    counts = {}
    for c in data["cards"]:
        counts[c["status"]] = counts.get(c["status"], 0) + 1
    print("Indexed %d cards from %s" % (data["card_count"], cards.cards_dir()))
    print("Status: " + ", ".join("%s %d" % kv for kv in sorted(counts.items())))
    print("Wrote " + cards.index_path())


if __name__ == "__main__":
    main()
