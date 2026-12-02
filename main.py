from pathlib import Path

ENTRY = "I'm at 1%. I made you one last Memories video. It's twelve pictures of a rash set to Walking on Sunshine."


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    write_entry(Path("/output/entry.txt"))
