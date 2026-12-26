import os

from main import LINE, main


def test_line():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    low = LINE.lower()
    for keyword in ("sourdough", "cheddar", "gruyère", "mayo", "minutes", "low"):
        assert keyword in low, keyword


def test_main_writes_file():
    main()
    path = "/output/entry.txt" if os.path.exists("/output/entry.txt") else "./entry.txt"
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    test_line()
    test_main_writes_file()
    print("tests passed, chars:", len(LINE))
