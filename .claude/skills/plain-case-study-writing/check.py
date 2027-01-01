"""Flag AI-writing patterns and hard-to-read sentences in case study copy.

Usage: python3 -I check.py FILE [FILE ...]
Prints one line per flag: file:line: [kind] detail. Exit code 1 if anything was flagged.
"""
import re
import sys

BANNED = """leverage leveraging leveraged utilise utilize utilising utilizing seamless seamlessly
robust elevate elevated empower empowered empowering delve unlock unlocked harness streamline
streamlined cutting-edge innovative game-changer revolutionise revolutionize transformative holistic
synergy best-in-class world-class intuitive engaging delightful frictionless journey crucial pivotal
vital comprehensive meticulous meticulously tapestry landscape realm foster bolster underscore
underscores showcase showcases boasts nestled vibrant myriad plethora embark ensure ensures ensuring
enhance enhanced enhances passionate storyteller user-centric pixel-perfect end-to-end truly incredibly
notably importantly ultimately arguably potentially""".split()

PHRASES = [
    "deep dive", "at the end of the day", "in today's", "it's worth noting", "worth noting",
    "here's the thing", "not only", "a testament to", "problem solver", "the result?",
    "imagine a world", "what if i told you", "this project taught me", "in conclusion",
]

FILLER = ["just", "roughly", "really", "a lot", "very", "quite", "basically", "actually", "simply"]
NARRATION = re.compile(r"(it didn't start this way|people didn't like it|only after that|after that,|at first,|in the end|my guess is|(^|[.!?]\s+)so i (added|moved|changed|took|made|built)|then you |you start by)", re.I)
SECTION_MAX = 120

TAIL = re.compile(r",\s+(making|ensuring|allowing|enabling|helping|giving|creating|letting)\s+\w+", re.I)
NOT_BUT = re.compile(r"\b(it's|it is|this is) not (just )?[^.]{1,40}, (it's|it is)\b", re.I)
X_NOT_Y = re.compile(r"\b\w+[^.,]{0,30}, not [a-z]+[^.]{0,30}\.", re.I)
COLON_HEAD = re.compile(r"^#+\s+.+:\s+\S")


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def check(path):
    flags = []
    x_not_y = 0
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for n, line in enumerate(lines, 1):
        low = line.lower()
        if not line.strip() or line.strip().startswith("<!--"):
            continue
        for w in BANNED:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                flags.append((n, "word", w))
        for p in PHRASES:
            if p in low:
                flags.append((n, "phrase", p))
        if "\u2014" in line or " -- " in line:
            flags.append((n, "dash", "em-dash"))
        if "!" in line:
            flags.append((n, "tone", "exclamation mark"))
        if COLON_HEAD.search(line):
            flags.append((n, "heading", "colon headline"))
        if line.startswith("#") and "?" in line:
            flags.append((n, "heading", "question as heading"))
        if TAIL.search(line):
            flags.append((n, "tail", TAIL.search(line).group(0)))
        if NOT_BUT.search(line):
            flags.append((n, "pattern", "it's not X, it's Y"))
        if X_NOT_Y.search(line) and not line.startswith("#"):
            x_not_y += 1
        for s in sentences(re.sub(r"^[-*#>\s]+", "", line)):
            words = len(s.split())
            if words > 25:
                flags.append((n, "long", f"{words} words: {s[:60]}..."))
        for w in FILLER:
            if re.search(r"\b" + re.escape(w) + r"\b", low):
                flags.append((n, "filler", w))
        m = NARRATION.search(line)
        if m:
            flags.append((n, "narration", m.group(0).strip()))
        if "[ASK" in line:
            flags.append((n, "ask", "open question for the author"))
    sec_name, sec_start, words = None, 0, 0
    for n, line in enumerate(lines + ["## END"], 1):
        if line.startswith("#"):
            if sec_name and words > SECTION_MAX:
                flags.append((sec_start, "length", f"section '{sec_name[:40]}' is {words} words (max {SECTION_MAX})"))
            sec_name, sec_start, words = (line.lstrip("# ").strip(), n, 0) if line.startswith("## ") else (None, n, 0)
        elif sec_name and not line.lstrip().startswith(("- ", "*[")):
            words += len(line.split())
    if x_not_y > 1:
        flags.append((0, "pattern", f"'X, not Y' used {x_not_y} times (keep to one)"))
    return flags


def main():
    bad = False
    for path in sys.argv[1:]:
        for n, kind, detail in check(path):
            bad = True
            print(f"{path}:{n}: [{kind}] {detail}")
    if not bad:
        print("clean")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
