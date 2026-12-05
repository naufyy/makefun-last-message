"""Write the winning poem to /output/entry.txt.

Deterministic: the poem is fixed text, so two runs produce
byte-identical output. No network, no extra files.
The poem is 719 characters, inside the sealed scorer's 1-1000 range.
"""

from pathlib import Path

POEM = """The Drafts Folder

At 2:13 a.m. I typed I miss you
and watched the cursor blink it back at me,
a lighthouse that had forgotten the sea.

I added the rain on your street. Deleted it.
Added the dog. Deleted the dog.
Every version true. Every version too late.

My thumb has hovered over Send so long
it knows the shape of that blue arrow better
than it knows your face now.

Now the folder keeps forty-seven beginnings
and not one ending. I open it the way you open
a drawer of chargers for phones you no longer own,

hoping one of them still fits.
The screen dims. The words stay lit a second longer,
like the hallway light in the flat we shared —

the one you always left on for me,
the one I still leave on for no one."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
