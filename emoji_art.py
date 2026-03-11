#!/usr/bin/env python3
"""Emoji art — render text using emoji characters."""
import sys
EMOJI_FONT = {c: rows for c, rows in {
    'H': ["🟦⬜🟦⬜🟦","🟦⬜🟦⬜🟦","🟦🟦🟦🟦🟦","🟦⬜🟦⬜🟦","🟦⬜🟦⬜🟦"],
    'I': ["🟦🟦🟦","⬜🟦⬜","⬜🟦⬜","⬜🟦⬜","🟦🟦🟦"],
    ' ': ["⬜","⬜","⬜","⬜","⬜"],
}.items()}
def render(text):
    text = text.upper()
    for row in range(5):
        line = ""
        for c in text:
            if c in EMOJI_FONT: line += EMOJI_FONT[c][row] + "⬜"
            else: line += "⬜⬜⬜⬜"
        print(line)
if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "HI"
    render(text)
