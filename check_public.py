"""Fail if anything teacher-only is in the repository, now or in its history."""
import pathlib, re, subprocess, sys

NAMES = re.compile(r"_solution\.ipynb$|TEACHER|APP_LAB_ANSWERS|demo_scores\.csv|Teacher_lab_answers|secrets\.toml$|(^|/)\.env$", re.I)
TEXT = {
    "speaker notes": re.compile(r"<aside|\*{0,2}Time:\*{0,2}\s*\d+\s*(minute|second)", re.I),
    "answers": re.compile(r"TEACHER SOLUTION|Marking scheme|\*\*Answers?:?\*\*|Homework marking guide"),
    "private claude.ai link": re.compile(r"claude\.ai/(code/)?artifact"),
    "possible API key": re.compile(r"API_KEY\s*=\s*[\"'][A-Za-z0-9_\-]{16,}"),
}
SKIP = {"check_public.py", "WEBSITE_BRIEF.md"}

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout.splitlines()

bad = []
for p in sorted(set(git("log", "--all", "--name-only", "--format=")) | set(git("ls-files", "-co", "--exclude-standard"))):
    if NAMES.search(p): bad.append(f"{p}: teacher-only or secret file (now or in history)")
for p in map(pathlib.Path, git("ls-files", "-co", "--exclude-standard")):
    if p.name in SKIP or not p.is_file(): continue
    if p.suffix.lower() in {".zip", ".pptx"}:
        bad.append(f"{p}: cannot be checked, publish the files inside or a PDF"); continue
    if p.suffix.lower() == ".pdf":
        r = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True); s = r.stdout
        if r.returncode: bad.append(f"{p}: could not read this PDF"); continue
    else:
        s = p.read_text(encoding="utf-8", errors="ignore")
    bad += [f"{p}: {k}" for k, rx in TEXT.items() if rx.search(s)]
print("\n".join(bad) or "OK: nothing teacher-only found"); sys.exit(bool(bad))
