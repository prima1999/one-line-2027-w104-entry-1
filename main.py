import os as _os

SENTENCE_PARTS = [
    "By December 2027 one Bitcoin will buy the warung,",
    "the motorbike and the land under both,",
    "grandma's gold will sleep in a biscuit tin,",
    "and her phone's AI will read her blood test aloud over coffee.",
]


def write_entry():
    sentence = " ".join(SENTENCE_PARTS)
    target_dir = _os.environ.get("OUTPUT_DIR", "/output")
    _os.makedirs(target_dir, exist_ok=True)
    with open(_os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")


if __name__ == "__main__":
    write_entry()
