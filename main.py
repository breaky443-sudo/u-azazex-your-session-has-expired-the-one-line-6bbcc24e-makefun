"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (<=199 chars): the expired-session notice rewritten
as funny and as painful as possible. The joke is built on a deadpan
corporate voice that admits it saved the login but never the work --
the punchline lands on the final words, and the sting is the three
hours the reader just lost to a login screen.
Revision note: 7 candidates scored on timing, originality, economy
and sting; the winner was revised twice -- first to name the lost
work concretely ("three hours"), then to sharpen the deadpan close.
"""

import os
import tempfile

ENTRY = (
    "Your session has expired. Please log in again. "
    "We kept your login safe. "
    "We did not keep your three hours of work. "
    "We never said we would."
)


def main():
    # Gate: exactly one line, 1-199 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry fails gate"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
