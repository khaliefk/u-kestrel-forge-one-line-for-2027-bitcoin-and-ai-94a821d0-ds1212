"""Write one honest, checkable 2027 prediction about Bitcoin and AI agents."""

import os

FRAGMENTS = (
    "40% odds: by Dec 2027, untrusted text will prompt-inject ",
    "an AI agent with Bitcoin signing authority ",
    "into an irreversible transfer of at least $1m, disclosed as theft.",
)


def build_line():
    return "".join(FRAGMENTS)


def validate(line):
    cleaned = line.strip()
    if cleaned != line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no padding")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not cleaned:
        raise ValueError("entry must not be only whitespace")
    return line


def output_path():
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(".", "entry.txt")


def write_entry(line):
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


def main():
    line = validate(build_line())
    path = write_entry(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
