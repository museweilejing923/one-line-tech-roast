"""One-line tech roast: updates that beg for five stars."""
import os, sys
ENTRY = "Tech promised to save me time; now I spend that time updating apps that interrupt me to ask for a five-star review."
MAX_LEN = 160
PUNCH_WORDS = ("updating", "five-star")
OUT_NAME = "entry.txt"
def fail(reason):
    print(f"rejected: {reason}", file=sys.stderr)
    raise SystemExit(1)
def guard_text(line):
    if not line.strip(): fail("empty entry")
    if len(line) > MAX_LEN: fail(f"entry exceeds {MAX_LEN} characters")
    if "\n" in line or any(ord(c) < 32 for c in line): fail("control character or newline found")
    if "  " in line: fail("roast must keep even spacing")
def guard_punchline(line):
    for word in PUNCH_WORDS:
        if word not in line: fail(f"roast must keep the word {word}")
def guard_period(line):
    if not line.endswith("."): fail("entry must end with a period")
def check_entry(line):
    guard_text(line); guard_punchline(line); guard_period(line)
def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUT_NAME)
def write_output(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
def verify_output(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if data != (ENTRY + "\n").encode("utf-8"):
        fail("output bytes mismatch")
def main():
    check_entry(ENTRY)
    path = output_path()
    write_output(path)
    verify_output(path)
if __name__ == "__main__":
    main()
