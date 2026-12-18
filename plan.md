# Execution Plan: One Line — The Fridge at Midnight

- **Bounty:** `u-gemsen-one-line-the-fridge-at-midnight-e79e7f03` — *"One Line: The Fridge at Midnight"*
- **Repository:** `/home/mika/workspace/vivlos/misc/makefun/entry-fridge`
- **Rules source:** `../fridge-kit/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03-kit/RULES.txt`
- **Runtime (grader):** `python3 -P -s /bot/main.py` (Python 3.13; `-P` omits the script directory from `sys.path`, `-s` omits user site-packages)

---

## 1. Goal and Judging Criteria

### Goal

Build a self-contained, Python 3 stdlib-only entry program (`main.py`) in `/home/mika/workspace/vivlos/misc/makefun/entry-fridge` that validates and writes the fixed competition sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) as UTF-8 bytes with **no trailing newline**, then commit `plan.md` (`plan` commit) followed by `main.py` (`feat` commit).

### Fixed Entry Line (Immutable — Byte for Byte)

Use this sentence **exact byte for byte**. Never rewrite, reword, punctuate, trim, or extend it:

```text
I opened the fridge at midnight and the light came on flat and patient, like a manager, and said: this meeting could have been an email.
```

Exact reference values for `entry.txt`:

| Property | Exact Expected Value |
| --- | --- |
| Character count | `136` |
| Byte count (UTF-8) | `136` |
| Trailing byte | `.` (`0x2e`), **no** trailing `\n` or `\r\n` |
| SHA-256 | `3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464` |

### The Gate (Verbatim from `RULES.txt`, lines 14–15)

> ## The gate
> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 280 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### The Judge Brief (Verbatim from `RULES.txt`, lines 20–33)

> You are a deadpan comedy club emcee who has heard every fridge joke twice. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, the winning line earning a spot as the sponsor's next midnight post.
>
> Each entry is a single sentence of up to 280 characters, written to be the funniest line about opening the fridge at midnight. You will be shown two one-liners, Entry A and Entry B. Pick the line that gets the bigger laugh.
>
> Weigh them on these, most important first:
> 1. It is the funniest line about opening the fridge at midnight, a real joke about that exact late-night moment; anything that drifts off that scene loses to any entry on the subject.
> 2. It surprises: a twist, a turn or an absurd comparison the reader does not see coming, and the surprise is the engine of the laugh.
> 3. It is built cleanly as a joke, with a setup and a payoff that both fit in one sentence and not a word wasted.
> 4. It feels true to the late-night fridge run, so the reader recognise themselves or someone they know in it.
> 5. It avoids the stock moves of fridge jokes, such as the sad light, the snack raid or the diet vow, or turns them in a way that feels new.
>
> A line that has to be explained is rarely funny. Length for its own sake does not count.
>
> Two one-liners are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

*(In pairwise grading, the judge compares two entries labelled A and B in both orders with no ties and assigns a margin from 1 to 5. An entry that fails the gate gets Valid = 0, no rate, and no prize.)*

---

## 2. Exact Files Allowed and Forbidden

All paths below are relative to `/home/mika/workspace/vivlos/misc/makefun/entry-fridge` unless noted.

### Allowed to Touch

| File | Action in Execution Phase |
| --- | --- |
| `plan.md` | Already present at repo root; stage and commit as-is in Commit 1 (`plan`). |
| `main.py` | Create, refine, verify, and commit in Commit 2 (`feat`). |

### Ephemeral Local Verification Output (Never Stage or Commit)

- `out/entry.txt` — produced during local testing via `MAKEFUN_OUTPUT_DIR=out`. `.gitignore` already ignores `out/`. Never force-add or commit `out/`.

### Forbidden to Touch (Do Not Create, Edit, Delete, or Stage)

- `LICENSE`
- `README.md` (already contains the three live make.fun badges)
- `.gitignore` (already contains `out/`)
- `.makefun/owner.json`
- `../fridge-kit/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03-kit/RULES.txt` (and any other file in the kit directory)
- Any other file inside or outside `/home/mika/workspace/vivlos/misc/makefun/entry-fridge` (do not create helper modules, test files, `pyproject.toml`, `requirements.txt`, or edit anything outside the repository)

---

## 3. Ordered Execution Steps

Execute these steps strictly in order from `/home/mika/workspace/vivlos/misc/makefun/entry-fridge`.

### Step 1: Verify Preconditions

Run:

```sh
git status --short
git log --oneline -n 2
```

Confirm:
- Current working directory is `/home/mika/workspace/vivlos/misc/makefun/entry-fridge`.
- `HEAD` is `2b1d139 chore: license, owner wallet and readme badges`.
- `git status --short` shows only `?? plan.md` (no changes to `LICENSE`, `README.md`, `.gitignore`, or `.makefun/owner.json`).

### Step 2: Commit 1 — Commit `plan.md` (`plan`)

Stage **only** `plan.md` and commit it:

```sh
git add plan.md
git diff --cached --name-only
git commit -m "plan: add execution plan for fridge-at-midnight entry"
```

Confirm `git diff --cached --name-only` printed only `plan.md` before committing.

### Step 3: Create Initial `main.py` (Write 1 of 2)

> **Why two writes to `main.py`?** `RULES.txt` (`thinking_revised`, `min_file_writes 2`) requires that the final entrypoint content come from at least 2 distinct assistant messages that write or edit it. Splitting creation (Step 3) and validation/verbose hardening (Step 4) across two separate turns guarantees compliance with both the functional spec and the transcript gate.

Create `main.py` with Python 3 stdlib imports only (`hashlib`, `os`, `pathlib`), the exact constants, and the initial core write path:

```python
"""Entry program for make.fun bounty u-gemsen-one-line-the-fridge-at-midnight-e79e7f03."""

import hashlib
import os
from pathlib import Path

FRIDGE_LINE = "I opened the fridge at midnight and the light came on flat and patient, like a manager, and said: this meeting could have been an email."
CHAR_LIMITS = (1, 280)
OUTPUT_FILENAME = "entry.txt"


def build_entry(text: str | None = None) -> str:
    """Validate and return the entry sentence."""
    candidate = FRIDGE_LINE if text is None else text
    min_chars, max_chars = CHAR_LIMITS
    if len(candidate) < min_chars or len(candidate) > max_chars:
        raise SystemExit(
            f"Gate failed: entry must be {min_chars} to {max_chars} characters, "
            f"got {len(candidate)}."
        )
    return candidate


def write_entry(out_dir: str | Path) -> Path:
    """Create out_dir and write entry.txt as UTF-8 bytes with no trailing newline."""
    entry = build_entry()
    payload = entry.encode("utf-8")
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    return output_path


def main() -> None:
    """Write the entry file to MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)


if __name__ == "__main__":
    main()
```

Smoke-test the initial file:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

### Step 4: Harden `main.py` to Final Exact Shape (Write 2 of 2)

In a **separate assistant turn**, edit `main.py` to add:
1. Full module and function docstrings.
2. Strict `build_entry(text=None)` validation in order:
   - Default selection using explicit `if text is None` (NEVER `text or FRIDGE_LINE`, which would mask `""`).
   - `isinstance(candidate, str)` check -> `SystemExit` with clear message on failure.
   - UTF-8 encodability check (`candidate.encode("utf-8")`, catching `UnicodeEncodeError`) -> `SystemExit` with clear message on failure.
   - Character count check within `CHAR_LIMITS = (1, 280)` -> `SystemExit` with clear message on failure.
   - Non-whitespace-only check (`not candidate.strip()`) -> `SystemExit` with clear message on failure.
   - Return `candidate` verbatim without mutating or stripping it.
3. Verbose reporting in `main()` when `os.environ.get("MAKEFUN_VERBOSE") == "1"`:
   - Read back the written bytes from `output_path.read_bytes()` and print character count, byte count, and SHA-256 hex digest.

The final `main.py` must match this exact shape:

```python
"""Entry program for make.fun bounty u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.

Writes the competition entry sentence ("One Line: The Fridge at Midnight") to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``) as UTF-8 bytes
with no trailing newline, enforcing the 1 to 280 character non-whitespace gate.
"""

import hashlib
import os
from pathlib import Path

FRIDGE_LINE = "I opened the fridge at midnight and the light came on flat and patient, like a manager, and said: this meeting could have been an email."
CHAR_LIMITS = (1, 280)
OUTPUT_FILENAME = "entry.txt"


def build_entry(text: str | None = None) -> str:
    """Validate and return the entry sentence without mutating it.

    When ``text`` is ``None``, validates and returns ``FRIDGE_LINE``.
    Raises ``SystemExit`` with a clear message if the value is not a ``str``,
    cannot be encoded as UTF-8, falls outside ``CHAR_LIMITS``, or consists
    solely of whitespace.
    """
    candidate = FRIDGE_LINE if text is None else text

    if not isinstance(candidate, str):
        raise SystemExit(
            f"Gate failed: entry must be str, got {type(candidate).__name__}."
        )

    try:
        candidate.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(
            f"Gate failed: entry is not valid UTF-8 text ({exc})."
        ) from exc

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if char_count < min_chars or char_count > max_chars:
        raise SystemExit(
            f"Gate failed: entry must be {min_chars} to {max_chars} characters, "
            f"got {char_count}."
        )

    if not candidate.strip():
        raise SystemExit("Gate failed: entry must not be whitespace-only.")

    return candidate


def write_entry(out_dir: str | Path) -> Path:
    """Create ``out_dir`` if needed and write ``entry.txt`` as UTF-8 bytes.

    Writes the validated entry with no trailing newline and returns the output
    file path.
    """
    entry = build_entry()
    payload = entry.encode("utf-8")
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    return output_path


def main() -> None:
    """Write the entry file to ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

    When ``MAKEFUN_VERBOSE=1``, prints the character count, byte count, and
    SHA-256 hex digest of the written file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = output_path.read_bytes()
        chars = len(raw.decode("utf-8"))
        byte_count = len(raw)
        digest = hashlib.sha256(raw).hexdigest()
        print(
            f"wrote {output_path}: {chars} chars, {byte_count} bytes, "
            f"sha256 {digest}"
        )


if __name__ == "__main__":
    main()
```

**Required shape checklist for `main.py`:**
- [ ] Imports strictly Python 3 stdlib: `hashlib`, `os`, `pathlib` (`Path`) — nothing else.
- [ ] `FRIDGE_LINE` holds the exact 136-character sentence on a single literal line.
- [ ] `CHAR_LIMITS = (1, 280)` and `OUTPUT_FILENAME = "entry.txt"`.
- [ ] `build_entry(text=None)` validates `str`, UTF-8 encodability, character count in `(1, 280)`, and not whitespace-only; raises `SystemExit` with a clear message on failure.
- [ ] `write_entry(out_dir)` creates `out_dir` (`parents=True, exist_ok=True`) and writes `entry.txt` as UTF-8 bytes with no trailing newline.
- [ ] `main()` reads `MAKEFUN_OUTPUT_DIR` defaulting to `"/output"`, calls `write_entry(out_dir)`, and prints chars, bytes, and sha256 when `MAKEFUN_VERBOSE=1`.
- [ ] Module and function docstrings present.
- [ ] Ends with `if __name__ == "__main__": main()`.

### Step 5: Run All Verification Checks

Execute every command in Section 4 below and confirm all pass with the exact expected values. Do not proceed to Step 6 until every single check passes.

### Step 6: Commit 2 — Commit `main.py` (`feat`)

Stage **only** `main.py` and commit it:

```sh
git add main.py
git diff --cached --name-only
git commit -m "feat: add fridge-at-midnight entry generator"
```

Confirm `git diff --cached --name-only` printed only `main.py` before committing, then verify final repository state:

```sh
git status --short
git log --oneline -n 3
git show --stat HEAD~1
git show --stat HEAD
```

---

## 4. Definition of Done and Verification Commands

All checks below must pass from `/home/mika/workspace/vivlos/misc/makefun/entry-fridge`.

### Check 1: Verbose Execution Under Grader Flags (`-P -s`)

```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

**Must pass:**
- Exits with code `0`.
- Writes `out/entry.txt`.
- Prints:
  `wrote out/entry.txt: 136 chars, 136 bytes, sha256 3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464`

### Check 2: Exact Output Bytes, Length, SHA-256, and No Trailing Newline

```sh
sha256sum out/entry.txt
wc -c -m out/entry.txt
python3 -P -s -c '
import hashlib
from pathlib import Path

raw = Path("out/entry.txt").read_bytes()
text = raw.decode("utf-8")
expected = "I opened the fridge at midnight and the light came on flat and patient, like a manager, and said: this meeting could have been an email."

assert text == expected, f"text mismatch: {text!r}"
assert len(text) == 136, f"expected 136 chars, got {len(text)}"
assert len(raw) == 136, f"expected 136 bytes, got {len(raw)}"
assert raw.endswith(b"."), f"expected trailing period, got {raw[-4:]!r}"
assert not raw.endswith((b"\n", b"\r")), "unexpected trailing newline"
digest = hashlib.sha256(raw).hexdigest()
assert digest == "3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464", f"sha256 mismatch: {digest}"
print("PASS: out/entry.txt exact match (136 chars, 136 bytes, ends with ., sha256 verified)")
'
```

**Must pass:**
- `sha256sum out/entry.txt` prints `3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464  out/entry.txt`.
- `wc -c -m out/entry.txt` prints `136 136 out/entry.txt`.
- Python assertion script exits `0` and prints `PASS: ...`.
- `out/entry.txt` ends with the period `.` (`0x2e`), with no trailing newline.

### Check 3: Gate Rejection Tests (`SystemExit`) and Boundary Tests

```sh
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

assert main.build_entry() == main.FRIDGE_LINE
assert main.build_entry("a") == "a"
assert main.build_entry("a" * 280) == "a" * 280

invalid_cases = [
    ("empty string", ""),
    ("whitespace only", "   \t\n  "),
    ("281-character string", "a" * 281),
    ("non-str int", 42),
    ("non-str bytes", b"fridge"),
    ("unpaired surrogate (invalid UTF-8)", "\ud800"),
]

for label, value in invalid_cases:
    try:
        main.build_entry(value)
    except SystemExit as exc:
        assert str(exc), f"empty SystemExit message for {label}"
        print(f"PASS rejected {label}: {exc}")
    else:
        raise AssertionError(f"FAIL: {label} did not raise SystemExit")

print("PASS: all gate validation checks passed")
'
```

**Must pass:**
- Default `build_entry()` returns `FRIDGE_LINE`.
- 1-character and 280-character strings succeed.
- Empty string (`""`), whitespace-only string, 281-character string, non-`str` values, and unpaired surrogate (`"\ud800"`) each raise `SystemExit` with a non-empty, clear message.
- Exits with code `0`.

### Check 4: Silent Non-Verbose Run

```sh
output="$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)"
test -z "$output" && echo "PASS: silent when MAKEFUN_VERBOSE is unset"
```

**Must pass:**
- Prints `PASS: silent when MAKEFUN_VERBOSE is unset` and exits `0`.

### Check 5: Git History and Forbidden-File Audit

```sh
git status --short
git diff 2b1d139 -- LICENSE README.md .gitignore .makefun/owner.json
git log --oneline -n 3
```

**Must pass:**
- `git status --short` produces empty output (clean working tree; `out/` ignored).
- `git diff 2b1d139 -- LICENSE README.md .gitignore .makefun/owner.json` produces empty output.
- `git log --oneline -n 3` shows three commits in order from newest to oldest:
  1. `feat: add fridge-at-midnight entry generator` (touches only `main.py`)
  2. `plan: add execution plan for fridge-at-midnight entry` (touches only `plan.md`)
  3. `2b1d139 chore: license, owner wallet and readme badges`

---

## 5. Risks and Fallbacks

| Risk | Mitigation / Fallback |
| --- | --- |
| **Text drift on `FRIDGE_LINE`** (typo, missing space, smart quotes, trailing newline, or accidental rewording) | The line is fixed byte for byte (`136` chars, `136` bytes, sha256 `3d97caba826a165505c034deeaa9fec2dd54c183c645beb865b79086de3ae464`). Keep it as a single-line string literal. **If any check fails, fix `main.py` — never rewrite, reword, punctuate, or extend the sentence.** |
| **Falsy fallback bug (`text or FRIDGE_LINE`)** allowing `""` to silently pass the gate | Always use `candidate = FRIDGE_LINE if text is None else text`. **A failed gate check is always fixed by validating more strictly in `build_entry()`, never by relaxing checks or changing the text.** |
| **Trailing newline written to `entry.txt`** (e.g., via `print()` or `"\n"`) | Always write via `output_path.write_bytes(entry.encode("utf-8"))`. Re-run Check 2 to confirm `raw.endswith(b".")` and byte count is `136`. |
| **Grader `-P -s` import failure** from non-stdlib or sibling module imports | Import only `hashlib`, `os`, and `pathlib`. Keep all code inside `main.py` and always test with `python3 -P -s main.py`. |
| **Default `/output` permission error on local machine** | Locally `/output` is usually root-owned; that is expected. Keep `"/output"` as the default in `main()` for the make.fun sandbox, and always pass `MAKEFUN_OUTPUT_DIR=out` for local runs. |
| **Accidental modification or staging of forbidden files / `out/`** | Always stage explicitly (`git add plan.md`, then `git add main.py`), never `git add .` or `git add -A`. If a forbidden file was modified by mistake, restore it immediately with `git checkout -- <file>` before committing. |
| **Single-write transcript gate failure (`thinking_revised`, `min_file_writes 2`)** | Follow Steps 3 and 4 in two distinct assistant turns so `main.py`'s final content comes from at least two write/edit turns. |
