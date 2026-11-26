"""Texts From Your Future Self — make.fun one-line text entry.

This program writes a single funny text message, supposedly sent back
in time by the entrant's future self, to /output/entry.txt. The joke
has to land with no setup and no context, so the message is kept short
and self-contained. Only the Python standard library is used.
"""

ENTRY_TEXT = "Hey, it's you from 2046. The password is still 'password123' and I'm STILL mad about it. Buy the dip. No - the OTHER dip. The guac one. Trust me."

import os

if not ENTRY_TEXT:
    raise ValueError("entry text must not be empty")
if len(ENTRY_TEXT) >= 200:
    raise ValueError("entry text must be under 200 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY_TEXT)
