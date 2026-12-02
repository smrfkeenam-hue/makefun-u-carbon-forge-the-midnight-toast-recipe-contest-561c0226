import os
from pathlib import Path

ENTRY = (
    "Miso-Caramel Midnight Toast\n"
    "1 thick slice sourdough; 1 tbsp soft butter; 1 tsp white miso; "
    "2 tsp honey; 1/2 tsp toasted sesame seeds.\n"
    "Toast until deep golden and crisp-edged. Mash the butter and miso "
    "with a fork into a glossy paste, then spread it edge to edge at once "
    "so it melts into every crackle. Drizzle the honey in thin ribbons, "
    "scatter the sesame seeds, and wait 30 seconds for the top to turn "
    "sticky and shiny. Bite in: shattering crust, salty-sweet butter and "
    "nutty sesame, like caramel with a savory secret. One toaster, one "
    "fork, five sleepy minutes."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
