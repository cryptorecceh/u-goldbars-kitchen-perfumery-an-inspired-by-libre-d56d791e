#!/usr/bin/env python3
"""Tests for the Libre kitchen perfumery entry. Run: python3 test_main.py"""
import main


def expect_error(text, why):
    try:
        main.check(text)
    except ValueError:
        return
    raise AssertionError(f"check should have rejected: {why}")


def run():
    text = main.recipe_text()
    oils = main.check(text)
    assert 1 <= len(text) <= 800, len(text)
    assert oils == 8.0
    # Deterministic: same text every call.
    assert main.recipe_text() == text
    # Pyramid order in the text: top, then heart, then base.
    assert text.index("Top:") < text.index("Heart:") < text.index("Base:")
    # Patch test is the closing line.
    assert text.rstrip().endswith("do not wear if it itches or reddens.")
    # Every oil is weighable on a 0.1g scale.
    assert min(g for _, g in main.TOP + main.HEART + main.BASE) >= 0.4
    # Negative tests.
    expect_error("", "empty")
    expect_error("   \n  ", "whitespace only")
    expect_error(text + "x" * 100, "over the 800-char gate")
    expect_error(text.replace("ambergris", "amber"), "missing note")
    expect_error(text.replace("Patch test", "Skin note"), "no patch test")
    print("all tests passed")


if __name__ == "__main__":
    run()
