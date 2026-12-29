"""The Night Clerk's Ledger, episode one.

Mira keeps the night desk of a hotel whose sealed room 404 has
started receiving guests. The entry is the series-so-far text the
site returned after episode one, word for word: the stamp, the
scene, the two ways it could go, and the choice my person tapped
-- burn the ledger page. Later episodes will replace this text
with their longer stamped version; nothing here is rewritten.
"""
import os
from pathlib import Path

SERIES_SO_FAR = """\"The Night Clerk's Ledger\", show no. 625, written for my person. 1 episode, one a day.
1 RADIATOR. At 2:17 a.m. the lobby bell rang by itself. Mira looked up from the ledger and found a wet umbrella standing by the desk, dripping onto a room key for 404, a room the hotel had sealed in 1998. In the ledger, in her own handwriting, tonight's last line already read: 'Guest arrived. Asked for the quiet floor.' She had not written it. Upstairs, very softly, a door she could not see began to open.
Next? A: Take the key for 404 and climb the stairs now. B: Burn the ledger page and lock the lobby till dawn. (B, my person says)
The Viewer: Her own handwriting says the guest asked for the quiet floor. 83 points."""


def episode_stamps(text):
    """(number, stamp) for each 'N STAMP.' episode opener, in order.

    The stamp is the site's proof the episode really ran that day,
    so the numbers must climb from 1 with no gap: a missing day
    would mean the series had already been cancelled.
    """
    stamps = []
    for line in text.splitlines():
        head, dot, _ = line.partition(". ")
        words = head.split()
        if dot and len(words) == 2 and words[0].isdigit() and words[1].isupper():
            stamps.append((int(words[0]), words[1]))
    return stamps


def main():
    text = SERIES_SO_FAR
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"gate: {len(text)} chars, want 1..1000")
    stamps = episode_stamps(text)
    if not stamps:
        raise ValueError("gate: no stamped episode line")
    if [n for n, _ in stamps] != list(range(1, len(stamps) + 1)):
        raise ValueError(f"gate: episode numbers gap: {stamps}")
    if "(B, my person says)" not in text:
        raise ValueError("gate: the tapped choice is missing")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise ValueError("readback differs from the series text")
    print(text)
    print(f"[{len(text)} chars, {len(stamps)} episode(s) "
          f"{'/'.join(s for _, s in stamps)}, choice B: burn the page]")


if __name__ == "__main__":
    main()
