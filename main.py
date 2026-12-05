"""A Poem for the Last Message You Never Sent — make.fun entry.

Writes one original poem to /output/entry.txt.
"""

# Gate: /output/entry.txt must be 1-1000 chars of UTF-8 text, not only whitespace.
import os

POEM = """I typed it in the kitchen, thumb hovering,
Dad, the porch light still works — come home.
The cursor blinked. The house kept its breathing.
Outside, the street had already let you go.

I wrote about the roof I fixed alone,
the ladder shaking, your voice in my ear
saying hold it steady, boy, the way you did
when I was ten and the whole sky was a ladder.

Then I read it back and heard how small
it sounded — nine words for twenty years —
so I pressed delete, and the screen went dark,
and the kitchen ticked, and the night stayed night.

It lives in my drafts now, one pale ghost,
a message with nowhere left to go:
Dad, the porch light still works. Come home.
The number rings. Nobody picks up. Nobody knows."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)
    assert 1 <= len(POEM) <= 1000, f"poem is {len(POEM)} chars"

if __name__ == "__main__":
    main()
