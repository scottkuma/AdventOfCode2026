# AoC 2026 Day 3 (Foggy Forest): Code Review

**Reviewed:** `day03.py` (Parts 1 and 2), `tests/*` (18 example files), `input.txt`
**Python:** 3.15.3 · **Date:** 2026-12-16

---

## What I ran

| File | Expected P1 | Got P1 | Expected P2 | Got P2 |
|---|---|---|---|---|
| test1-1 … test1-4 | 1 each | 1, 1, 1, 1 ✅ | n/a | |
| test1-5 … test1-8 | 2 each | 2, 2, 2, 2 ✅ | n/a | |
| test1-9 | 5 | 5 ✅ | n/a | |
| test1-10 | 30 | 30 ✅ | n/a | |
| test2-1 … test2-4 | n/a | | 1 each | 1, 1, 1, 1 ✅ |
| test2-5, test2-6 | n/a | | 6 each | 6, 6 ✅ |
| test2-7 | n/a | | 5 | 5 ✅ |
| test2-8 | n/a | | 196 | 196 ✅ |
| **input.txt** | 368 (accepted) | **368** ✅ | 2072 (accepted) | **2072** ✅ |

Runtime on the real input is about **0.25 s** for both parts together (1,574 trees, so about 1.24 M pairs per part).

I also measured how often each square is found. **Part 1 finds each square exactly once** (368 hits). **Part 2 finds each square exactly twice** (4,144 hits for 2,072 distinct squares). This matters for a couple of the notes below.

---

## What you did well (keep doing these)

1. **The data structure fits the problem.** A `set` of `(row, col)` tuples gives O(1) membership tests, and the whole algorithm depends on those. Sparse coordinates are the right choice here, not a 2-D grid.
2. **You turned every example into a file.** All 18 maps from the puzzle text are in `tests/`, including the large "30" and "196" ones. That's why every example could be checked against the puzzle text.
3. **Part 2 uses a vector and a 90° rotation.** It's compact and correct, and `rot_cw` says exactly what it is. (In row/col coordinates with rows going down, `(dr, dc) → (dc, -dr)` really is clockwise on screen, so the name is accurate.)
4. **The square has a canonical key.** `tuple(sorted([a, b, c, d]))` is the standard way to make four points order-independent and hashable.
5. **The program layout is clean.** `parse` / `part1` / `part2` / `main` are separate, there's an `if __name__ == "__main__"` guard, and argparse makes the input file optional with a sensible default. You kept this structure across days, which is good.
6. **The conversion from tabs to spaces stuck.** This file uses 4-space indents from the start.

---

## Suggestions, ranked by importance

### 1. Record expected answers and automate the check (good habits, **highest value**)
The example files have no expected answers next to them. To verify them I had to compare 36 numbers against the puzzle text by hand. Running `day03.py` on a test file also prints both parts, so test1-10 shows "Part 2: 50", a meaningless number that's easy to misread later.

A small table of expected values, and a loop or pytest that asserts them, turns 18 files into a one-command regression check:

```python
EXPECTED = {
    "tests/test1-1.txt": (1, None),
    "tests/test2-8.txt": (None, 196),
    # ...
}
```

Run it before every refactor, and especially before you change the deduplication logic (see #5).

Also consider **zero-padded names** (`test1-01.txt`). Right now `ls` sorts `test1-10` between `test1-1` and `test1-2`.

### 2. Commit Day 3, and ignore `__pycache__` (git habits)
`git status` shows the entire `Day03/` folder as **untracked**, so none of this work is saved in history yet. `__pycache__/` is not in `.gitignore` either, so a careless `git add .` would commit compiled bytecode. Add `__pycache__/` to the repo `.gitignore` before the first Day 3 commit. You already ignore `input.txt`, which is good because AoC asks people not to publish inputs.

### 3. Remove dead code and leftovers (readability)
- `from pathlib import Path` (line 2) is never used.
- `--verbose` (lines 66–69) is parsed and never read. Either connect it to your debug prints or remove it.
- `trees = set()` on line 6 is immediately overwritten by the comprehension. Delete it.
- Commented-out `print`s (lines 29, 35) belong behind `if verbose:` or should be removed.
- `#We have a tree!` (lines 33 and 53) is misleading: at that point you have a **square**. Comments that contradict the code cost more than having no comment.

### 4. Make the coordinate code read like the math (style)
Indexing like `a[0]`, `b[1]`, `rot_cw[0]` makes the reader translate each time. Unpack instead:

```python
for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
    dr, dc = r2 - r1, c2 - c1
```

Smaller points:
- `-1*vector[0]` → `-vector[0]`.
- `c` means *column* in `parse` and in the comment on line 30 (`(r+s, c)`), but *corner* in `part1`/`part2`. The comment on line 30 uses both meanings at once. Names like `p3`/`p4` or `bottom_left`/`bottom_right` avoid the clash.
- Type hints: `set` → `set[tuple[int, int]]`. A `Point = tuple[int, int]` alias would make every signature clearer.
- Spacing is inconsistent: `combinations(sorted(trees),2)`, `[a,b,c,d]`, and `( (b[0] - a[0]), ... )`. Running a formatter such as `ruff format` or `black` would fix all of it at once.

### 5. Document the assumptions that make each part correct (robustness)
Both functions are correct, but they rely on facts the code doesn't state:

- **Part 1** relies on `sorted()` + `combinations` to guarantee that `b` is to the right of `a` (so `s > 0`) and that the square is found from its **top** edge only. Because of that, each square is found exactly once (I counted), and `unique_squares` is just a counter. That's fine, but it's worth either a comment ("each square found once via its top edge") or simply `count += 1`.
- **Part 2** rotates only clockwise. It still finds every square because of how sorted pairs line up with that one rotation direction, and in practice every square is found **exactly twice**. So the `set` is *required* there, not just defensive. Add a one-line comment saying so, so a future refactor doesn't "optimize" it away. If you ever do replace it with counting and halving, put the tests from #1 in place first.

Make these invariants explicit. They're the kind of thing that silently breaks when someone changes "sorted" or "cw".

### 6. Input parsing edge cases (robustness, low risk here)
- `line.strip()` also removes **leading** whitespace. If a line ever started with spaces, every column on it would shift left without any error. `line.rstrip("\n")` removes only what you intend to remove.
- Any character other than `#` is silently treated as ground. A stray character or a ragged line wouldn't raise an error. An `assert set(line) <= {"#", "."}` would catch a bad paste or the wrong file immediately.
- An empty file returns 0 for both parts, which is reasonable.

### 7. Efficiency (fine as is, worth knowing)
At 0.25 s there's nothing to fix. Two observations for when inputs grow:
- `part1` loops over all ~1.24 M pairs but only uses pairs on the **same row**. Grouping trees by row first (`collections.defaultdict(list)`) and pairing within each row skips nearly all of that work.
- Both parts call `sorted(trees)` and build the same pair stream. If profiling ever pointed here, you could sort once in `main` or `parse`.

Memory use is trivial: a set of ~1.6 k tuples plus the found squares.

### 8. Keep the notes current (minor)
`day3_notes.md` covers only Part 1 and stops mid-sentence ("This forms the 'top left' corner of the"). It also describes a row-by-row scan that the code no longer uses. A few lines on the Part 2 rotation idea, and why duplicates occur, would help you a year from now.

---

## Summary

The solution is **correct on all 18 examples and both real answers**, fast, and built on the right data structure. The biggest gains are in habits rather than algorithms:

1. Automate the example checks with expected answers.
2. Commit the day and ignore `__pycache__`.
3. Clean out dead code and misleading comments.
4. Unpack coordinates instead of indexing.
5. Write down the "found once / found twice" invariants that each part depends on.
