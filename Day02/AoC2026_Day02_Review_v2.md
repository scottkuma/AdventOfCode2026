# Advent of Code 2026, Day 2: Code Review (v2)

**Puzzle:** Day 2, *Fulminating Farmland*, both parts
**Files reviewed:** `Day02/day2a.py`, `Day02/day2b.py`, `Day02/test1-1.txt` to `test1-4.txt`, `Day02/test2-1.txt` to `test2-4.txt`, `Day02/input.txt`
**Python:** 3.15.3 (the project's `.venv`)

> This is a second pass. `AoC2026_Day02_Review.md` (v1) reviewed the same two scripts, which haven't changed since. What *has* changed is your test files: you split the examples into eight files, labeled by part. This version re-checks everything against the current files, ranks the issues, and adds a few points v1 missed. Where v1 already explains something in depth, I point to it rather than repeat it.

---

## What I ran

| Part | File | Program | Expected | Your result |
|---|---|---|---|---|
| 1 | `test1-1.txt` | `obbvb` | 16 | 16 ✅ |
| 1 | `test1-2.txt` | `roygbv` | 11 | 11 ✅ |
| 1 | `test1-3.txt` | `vbgyor` | 30 | 30 ✅ |
| 1 | `test1-4.txt` | `vvvvvv` | 35 | 35 ✅ |
| 1 | `input.txt` | 1,063 instructions | 3883 (accepted) | 3883 ✅ |
| 2 | `test2-1.txt` | `rybryb` | 32 | 32 ✅ |
| 2 | `test2-2.txt` | `vrvbvg` | 33 | 33 ✅ |
| 2 | `test2-3.txt` | `groovyyoyo` | 55 | 55 ✅ |
| 2 | `test2-4.txt` | `roygbvroygbvroygbv` | 103 | 103 ✅ |
| 2 | `input.txt` | 1,063 instructions | 6367 (accepted) | 6367 ✅ |

All ten pass. Both scripts take under 0.1 s when output goes to `/dev/null`.

I also fed them some bad inputs to check robustness (see item 1):

| Input | `day2a.py` | `day2b.py` |
|---|---|---|
| `ROY` (uppercase) | **`Dist = 3`**, silently wrong (`Pos = -3`) | `ValueError: list.index(x): x not in list` |
| `roygbX` (stray char) | **`Dist = 11`**, silently wrong | same `ValueError` |
| `ro` / `yg` on two lines | **`Dist = 12`**, the newline counted as a 1-step move | (not run) |

---

## What you did well

- **You acted on the testing advice.** Every example in the puzzle is now its own file, and the `test1-*` / `test2-*` names say which part each belongs to. That fixes v1's point that `test1.txt` was really a Part 2 example. Turning advice into a habit is how this exercise pays off.
- **`input.txt` is in `.gitignore`.** AoC asks people not to publish their inputs, and you set that up without being asked. `.DS_Store` is ignored too.
- **The `"^"` marker mirrors the puzzle's own diagram.** That makes the code easy to check against the text, and it neatly handles the "target is the color I'm standing on → distance 6" case.
- **Part 2's helper is better than Part 1's.** `fill_out_waypoints()` does a complete job, where `add_seq()` was a wrapper around `+`. You're improving within a single day.
- **Comments explain *why*,** for example: "eliminate it from "find" contention".
- **Part 2 prints a labeled final answer** and the executed order, which let me check your order against the puzzle's (`rrbbyy`, `rvvvbg`). Both match.
- **Good small habits:** `encoding="utf-8"`, `.strip()` on input (it's needed: `test1-1.txt` and the `test2-*` files end in a newline, but `test1-2` to `test1-4` don't), and specific `argparse` help text.

---

## Suggestions, ranked

### 1. (High) Part 1 can print a wrong answer with no error

This is the one that matters most, because it's a *silent* failure. The tables above show it happening.

`str.find()` returns `-1` when the character isn't there. `day2a.py` then:

- adds `-1` to `pos`;
- adds `abs(-1) = 1` to the distance, which **hides** the problem;
- does `waypoints[-1:]`, which keeps the last character and carries on.

So a capital letter, a stray character or an internal newline gives you a believable but wrong total. The `abs()` is a clue: with valid input the distance is always 1–6, so `abs()` never does anything. Its presence suggests that you weren't sure negatives were impossible. That's an assumption worth *stating* in code rather than patching over.

Fixes (pick one):
- Use `.index()` instead of `.find()`: same search, but it raises `ValueError` when the character is missing.
- Validate once after parsing, for example `assert set(program) <= set("roygbv"), set(program) - set("roygbv")`. This also gives Part 2 a clear error message in place of the cryptic `list.index(x)` one.

Part 2 is safer by luck: a `-1` never beats `max_dist = 0`, so it crashes later, at `program.index("")`. Crashing is better than a wrong answer, but the error message doesn't point at the cause.

### 2. (High) The expected answers still live only in your head

The eight example files are a big step forward, but each holds only the *program*. To know whether `day2b.py test2-3.txt` passed, you have to remember that the answer is 55. Today that's fine. Next week, while refactoring, it's easy to misremember.

The next step is to put the expected answer next to the input, in code. The examples are short, so a dictionary is enough:

```python
PART2_EXAMPLES = {"rybryb": 32, "vrvbvg": 33, "groovyyoyo": 55, "roygbvroygbvroygbv": 103}
for prog, expected in PART2_EXAMPLES.items():
    assert part2(prog) == expected, (prog, part2(prog), expected)
```

That needs `part1()` and `part2()` to be functions that take a string and **return** a number, which leads to item 3. (Your files can stay. A dictionary like this just records what each one should produce.)

### 3. (Medium) Structure: top-level script, no return values

Both files are one long top-level script. That's the same issue as Day 1, and you already know the fix from `day1_refactored.py`: `parse()`, `part1()`, `part2()` and `main()`, with `if __name__ == "__main__":`. Item 2 depends on this. You can't assert on a number that's only ever `print`ed.

Part 1 in particular has **no final answer line**. The answer only shows up because the last debug line happens to be `Pos = 3883, Dist = 3883`.

### 4. (Medium) Debug output is 3.5 MB for Part 2

New measurements on your input:

| Run | Lines | Bytes |
|---|---|---|
| `day2a.py input.txt` | 5,959 | 95 KB |
| `day2b.py input.txt` | 12,856 | **3.5 MB** |

v1 counted lines. The bytes tell more of the story. Part 2 prints 37 times as much as Part 1 with only about twice the lines. That's because `print(f"Remaining Program: {program}\n\n")` prints the *whole remaining list* on every step (and once more at the start). With *n* instructions, that's about *n²/2* characters of output, so the output itself is quadratic. Printed to a terminal, that's where nearly all the run time goes.

The trace was clearly useful while you were working it out. Keep it, but put it behind a `--verbose` flag (v1, section 2, shows three ways to do this). For a step-by-step trace, print the *count* remaining, or the last few items, not the whole list.

### 5. (Low) Part 2 does more work per step than it needs

This doesn't matter at 1,063 instructions, but it's a habit worth building (v1, section 5, has details):

- `Counter(program)` is rebuilt every step, and only its keys are used. Build counts **once** before the loop and decrement them as you go.
- `program.pop(program.index(...))` searches and shifts the list every step.

Together, those make the loop O(n²). With counts that you update, each step looks at no more than 6 colors, so the loop becomes O(n). I'll leave the details to you.

v1's modulo suggestion still stands as a stretch exercise: work out "distance to next color" from positions in the cycle without building strings. Check it against your current version on all eight files.

### 6. (Low) Smaller Python and readability points

These are all covered in v1, section 6, so I'll just list them:

- `"roygbv"` appears in 4–5 places. Use one `TRACK = "roygbv"` constant. `seq` is defined but never used in either file.
- `pos` is computed but never used in a result. Drop it or make it part of the trace.
- `str(waypoints[0])`: indexing a string already gives a string.
- `while len(program) > 0:` → `while program:`.
- `f"...{"".join(...)}"` reuses the outer quote type, which needs Python 3.12 or later. `''.join` inside works everywhere.
- `print("\n\n\n","*" * 10,"\n\n")` adds stray spaces between arguments.
- `# ** START HERE` is a leftover marker.
- Tabs vs. spaces (PEP 8 says spaces), as on Day 1.

### 7. (Low) Git and project layout

- **Commit one change at a time.** Commit `b941f0c`, "Rename day folders to two-digit format", also added the eight new test files and the v1 review. Later, `git log` won't show you when the tests came in or why. Keeping the rename and "add Part 1/2 example files" as separate commits makes history easier to read and easier to undo.
- **Example file naming differs between days.** Day 1 has `example.txt`, while Day 2 has `test1-1.txt` and so on. Either is fine, but one convention across days lets a future shared helper find them automatically. If the dictionary-of-asserts from item 2 replaces the files, this goes away.
- `.claude/` is now in `.gitignore`, so your local Claude settings and skill stay out of the repo.

---

## Summary

The solutions are correct on all eight examples and on your input, and your testing habits got noticeably better between v1 and now. The two things most worth doing next:

1. **Make bad input fail loudly** (`.index()` or a validation assert), because Part 1 currently gives believable wrong answers.
2. **Refactor into functions that return values, and assert the eight examples' answers in code.** Your example files are ready for it. What's missing is the expected answers.

After that, put the 3.5 MB trace behind a `--verbose` flag.
