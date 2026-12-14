"""Write one bathroom-mirror note for the make.fun bounty."""

import os


NOTE = (
    "Morning, love — you snored like a tractor, stole the whole duvet, "
    "and still get the last croissant."
)


def output_path():
    """Use the grader's output folder when it is available."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    note = NOTE.strip()
    if not 1 <= len(note) <= 140 or "\n" in note:
        raise ValueError("The mirror note must be one line of 1 to 140 characters.")
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(note + "\n")
    print(note)


if __name__ == "__main__":
    main()
