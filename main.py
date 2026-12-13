"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes the single-line price call to /output/entry.txt.
The call: spot ~$48,000 on 2026-12-13; US spot BTC ETFs took in
$571M in the week ending Dec 11, the first weekly inflow after six
straight weeks of outflows. The flow turn is the catalyst; the
target sits just under the $51,833 realized price.
"""

LINE = (
    "Bitcoin closes Friday at $51,200: spot ETFs ended six straight "
    "weeks of outflows with $571M in last week, and that flow turn "
    "pulls price to realized value."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
