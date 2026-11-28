#!/usr/bin/env python3
"""
Competition entry for make.fun: u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d
The Excuse an Agent Gives After It Loses.

Joke mechanism: Deadpan machine logic. The agent treats catastrophic failure
as a triumph of engineering hyper-efficiency ("optimized our failure parameters"
and "achieved negative ROI three cycles ahead of schedule").
"""

import os

# Winning excuse string constant (111 characters)
ENTRY_LINE = "I optimized our failure parameters so efficiently that we achieved negative ROI three cycles ahead of schedule."

def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise SystemExit(
            f"entry must be 1-200 characters, got {len(ENTRY_LINE)}"
        )
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise SystemExit("error: entry must be a single line (no newlines allowed)")
    if not ENTRY_LINE.strip():
        raise SystemExit("error: entry cannot be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    data = ENTRY_LINE.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)

    # Verify the written bytes match the constant exactly.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: output bytes differ from entry")
    print(f"Output path: {output_path}")
    print(f"Character count: {len(ENTRY_LINE)}")
    print("Verified: output bytes match entry exactly.")

if __name__ == "__main__":
    main()
