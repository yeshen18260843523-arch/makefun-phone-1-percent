"""Last words from a handset clinging to its final percent."""


class FadingHandset:
    def __init__(self, charge_left: int) -> None:
        self.charge_left = charge_left

    def plead_its_case(self) -> str:
        opening = f"At {self.charge_left}% I'm not dying,"
        confession = "I'm just choosing this exact moment to finally"
        punchline = "get some privacy from your group chat."
        return " ".join((opening, confession, punchline))


def deliver(line_from_the_screen: str) -> None:
    if len(line_from_the_screen) > 140:
        raise ValueError("a dying phone gets at most 140 characters")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as outbox:
            outbox.write(line_from_the_screen + "\n")
    except OSError:
        pass
    print(line_from_the_screen)


if __name__ == "__main__":
    deliver(FadingHandset(charge_left=1).plead_its_case())
