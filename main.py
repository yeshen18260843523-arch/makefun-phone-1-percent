"""Last-words department for a handset at one percent.

The bit, in one breath: the phone is not a victim of physics, it is a
survivor with standards. It endured the truly punishing load -- a
two-hour call with Mom, the kind where 'okay, bye' starts at minute
forty -- and it held that final percent like a medal. Then the owner
opened TikTok, and the phone made an executive decision.

That reversal is the whole joke: dying was not failure, it was
self-defense, filed at the exact moment the feed started autoplaying.
"""

from pathlib import Path

# The confession itself. Kept as a single literal so the character
# budget below is auditing exactly what ships, not a joined-up cousin.
FINAL_PERCENT_CONFESSION = (
    "I survived your mom's 2-hour call on 1%, then you opened TikTok. "
    "I didn't die — I chose death. It was self-defense."
)

CONTEST_CHARACTER_CEILING = 140
OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILENAME = "entry.txt"


def audit_the_epitaph(confession: str) -> str:
    """Refuse to ship an epitaph that breaks the contest's shape.

    One line, no stray whitespace at the edges, and comfortably inside
    the 140-character ceiling -- a dying phone does not get a sequel.
    """
    assert confession == confession.strip(), "epitaph has ragged edges"
    assert "\n" not in confession and "\r" not in confession, (
        "epitaph must stay on a single line"
    )
    assert 1 <= len(confession) <= CONTEST_CHARACTER_CEILING, (
        f"epitaph is {len(confession)} chars; ceiling is "
        f"{CONTEST_CHARACTER_CEILING}"
    )
    # The gag collapses without its two load-bearing details -- the
    # heroic 1% endurance feat and the app that finally broke it --
    # and the verdict has to land as a finished sentence.
    assert "1%" in confession and "TikTok" in confession, (
        "epitaph lost a load-bearing detail"
    )
    assert confession.endswith("."), "epitaph must end on its punchline"
    return confession


def deliver_to_the_morgue(confession: str) -> Path:
    """Write the line where the judges collect it.

    Preferred drop-off is /output/entry.txt. Some sandboxes lock that
    door, so an OSError there reroutes the body to a local entry.txt
    instead of crashing the funeral.
    """
    try:
        OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
        destination = OUTPUT_DIRECTORY / OUTPUT_FILENAME
        destination.write_text(confession + "\n", encoding="utf-8")
    except OSError:
        destination = Path.cwd() / OUTPUT_FILENAME
        destination.write_text(confession + "\n", encoding="utf-8")
    return destination


def pronounce_time_of_death() -> None:
    epitaph = audit_the_epitaph(FINAL_PERCENT_CONFESSION)
    deliver_to_the_morgue(epitaph)
    print(epitaph)


if __name__ == "__main__":
    pronounce_time_of_death()
