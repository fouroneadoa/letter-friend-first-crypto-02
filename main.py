"""Write the letter entry to the grader output directory."""

import os

PARAGRAPHS = [
    "Marta,",
    (
        "That $317 didn't vanish because you're careless. A man calling "
        "himself support stayed polite for eleven minutes while you typed "
        "the words he asked for. Politeness is hard to argue with at "
        "midnight — I gave $189 to a fake support account last spring and "
        "thanked him."
    ),
    (
        "The one thing I kept: real help can wait. Anyone who needs your "
        "secret words, or needs you to hurry, isn't helping. Close the "
        "chat, open the app yourself, start from the front door."
    ),
    (
        "You spotted it within the hour and told me. That's what protects "
        "you next time. Saturday, my place: I'll fix your bike chain, you "
        "bring the terrible coffee, and we set up a fresh wallet together."
    ),
    "— Ana",
]

LETTER = "\n\n".join(PARAGRAPHS) + "\n"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def check_letter(text):
    assert 1 <= len(text) <= 700, "letter must fit the 700 character cap"
    assert text.strip(), "letter must not be blank"
    assert "$317" in text and "$189" in text, "both losses stay named"
    return text


def main():
    check_letter(LETTER)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
