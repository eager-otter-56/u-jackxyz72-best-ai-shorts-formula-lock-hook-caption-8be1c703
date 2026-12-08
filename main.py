import os
import stat

ENTRY = (
    "Hook 0-2s: 06:00 alarm: 'My AI earned 347 points overnight\u2014one trade failed.' "
    "CapCut word-by-word captions, Anton Bold low, yellow times/$ only. "
    "Beats: 0-8 balance; 8-19 02:00 swap, 03:30 claim; 19-25 05:00 fail re-hook; "
    "25-30 payoff, loop to alarm. ElevenLabs 1.1x, 9:16 cut."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is whitespace only"
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert 1 <= len(back) <= 280 and back.strip()
    # The judge counts characters, not bytes; the em dash is 1 char / 3 bytes.
    assert len(back.encode("utf-8")) >= len(back)
    print(f"wrote {path}: {len(back)} chars")


if __name__ == "__main__":
    main()
