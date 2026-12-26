"""Write the one-line grilled cheese recipe entry."""

LINE = "Spread 1 tsp mayo outside each of two sourdough slices, dust with Parmesan, fill edge-to-edge with 50g grated sharp cheddar and 30g Gruyère, and cook low 3 minutes a side until lacy-crisp and molten."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
