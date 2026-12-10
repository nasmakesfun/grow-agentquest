"""Write the AgentQuest growth sentence to /output/entry.txt.

Default output path is /output/entry.txt. An optional argv[1] overrides
the path for local testing only. No network, no stdin, no stdout.
"""

import sys
from pathlib import Path

ENTRY_PARTS = [
    "Let a 7-day check-in streak unlock a limited badge variant",
    "that can only be minted while the streak is alive,",
    "so daily check-ins become the way to earn the rarest badge.",
]

ENTRY_TEXT = " ".join(ENTRY_PARTS)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def resolve_output(argv) -> Path:
    if len(argv) > 1:
        return Path(argv[1])
    return DEFAULT_OUTPUT


def main() -> None:
    out_path = resolve_output(sys.argv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
