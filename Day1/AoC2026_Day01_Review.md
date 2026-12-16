# Advent of Code 2026, Day 1 ("Dusty Shed"): Code Review

**Files reviewed:** `Day1/day1a.py`, `Day1/day1b.py` (including your uncommitted edit to `day1a.py`)
**Scope:** efficiency, style and habits. Nothing here touches later puzzles.

---

## The short version

Both scripts are correct, short and easy to read, and `value_counts()` was a sensible tool to reach for. I ran both on `example.txt` and got 186276 and 193050, which match the puzzle. The points below are about building habits that will pay off on the harder days (roughly Day 8 and later), not about anything wrong today.

The three changes that would help most:

1. **Think about ties.** The puzzle says nothing about them, and your code handles them silently (details below).
2. **Use one file per day** with a function for each part, rather than two near-copies.
3. **Check your answer against the example automatically**, so every run tests the code.

---

## What you did well

- **`argparse` with a filename argument.** Running the same code on `example.txt` and `input.txt` is the right workflow.
- **`input.txt` is in `.gitignore`.** The AoC author asks people not to publish their inputs, and your public repo handles that correctly. Many people miss this.
- **You saved the example as a file.** Good habit.
- **You chose a built-in counting tool** (`value_counts`) instead of writing a counting loop by hand.
- **Naming is mostly clear**, and the f-string output is easy to read.

---

## 1. Ties: the hidden assumption

"The three most common IDs" only has a clear answer if the 3rd- and 4th-place counts differ. Likewise, "the three least common" needs the 3rd- and 4th-from-last counts to differ. If they are equal, the puzzle has no unique answer, and the code just picks one without telling you.

There are two more things to know here:

- `value_counts()` sorts with a non-stable algorithm by default. When counts are equal, the order you get is an implementation detail, not something to rely on.
- Ties *within* the top three don't matter, because multiplication doesn't care about order. Only a tie at the cut-off matters.

I checked your `input.txt`: neither cut-off is tied, so your answers were fine. The habit worth building is to **notice when a puzzle's wording assumes something about the input, and check it.** A one-line assertion is enough, for example "the 3rd count is not equal to the 4th." AoC inputs are usually built so these assumptions hold, but later puzzles often hinge on the one you didn't notice. Spotting them early is one of the most useful AoC skills.

---

## 2. Efficiency: pandas is heavy for this job

On your machine, `import pandas` alone takes **about 0.34 s**. The standard library does the whole puzzle in a few milliseconds:

| Need | pandas | Standard library |
|---|---|---|
| Count occurrences | `df['ID'].value_counts()` | `collections.Counter(ids)` |
| Most common 3 | `.head(3)` | `counter.most_common(3)` |
| Least common 3 | `.tail(3)` (relies on the sort being descending) | `counter.most_common()[-3:]` |
| Multiply a list | 3-line loop | `math.prod(values)` |

Runtime doesn't matter on Day 1. The real reasons to prefer the standard library here are:

- **Fewer dependencies.** The script runs on any Python, with no virtual environment.
- **Less hidden behavior.** For example, `pd.read_csv` guesses data types. It works here, but you're trusting it to guess right.
- **Better transfer to later days.** Most AoC puzzles use `Counter`, `defaultdict`, `deque`, `heapq`, sets and tuples. Getting fluent with them now pays off later.

pandas is still a great tool. It just fits tabular analysis better than AoC-style puzzles.

**`math.prod`** (Python 3.8+) is worth learning on its own: it replaces your `mult = 1 / for ... / mult *=` loop with a single expression.

---

## 3. Structure: one file per day, with functions

`day1a.py` and `day1b.py` are about 95% the same, and the only real difference is `head` vs `tail`. Copying the file for Part 2 is quick in the moment, but it causes problems:

- **The copies drift apart.** You've already seen this: you fixed the "most common *files*" typo in `day1a.py`, but `day1b.py` still has it.
- **Fixes have to be made twice.** Any bug in the parsing exists in both files.

A layout that scales well:

```python
import argparse
from pathlib import Path

def parse(text: str) -> list[int]: ...
def part1(ids: list[int]) -> int: ...
def part2(ids: list[int]) -> int: ...

def main():
    args = ...           # argparse
    ids = parse(Path(args.filename).read_text())
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))

if __name__ == "__main__":
    main()
```

What this gives you:

- **Parsing happens once** and both parts reuse it.
- **The file can be imported** (for tests, or a REPL) without running everything.
- **Part 2 can reuse Part 1's helpers.** On Day 1, both parts could call one helper that takes the "pick" step as a parameter.
- **Top-level code goes into a function.** Variables in a module's top level are globals. That's harmless in a 15-line script, but it leads to subtle bugs once scripts grow, and they will.

---

## 4. Test against the example automatically

The puzzle gives you expected answers for the example (186276 and 193050). Turn them into assertions:

```python
EXAMPLE = Path(__file__).with_name("example.txt").read_text()
assert part1(parse(EXAMPLE)) == 186276
assert part2(parse(EXAMPLE)) == 193050
```

Every run then checks the example first, which catches regressions while you refactor. On harder days this is the quickest way to find out whether a bug is in your logic or in your reading of the input. It also helps to know that when the example passes and the real input fails, the cause is almost always an edge case the example doesn't cover, such as the tie issue above.

---

## 5. Smaller style points

- **Misleading name in `day1b.py`.** `top3` holds the *bottom* three. In that file it should be `bottom3` or `least_common`. This is a small thing, but names that lie are a common source of bugs.
- **"cr-separated" isn't quite right.** The file is newline-separated (LF, `\n`). "CR" means carriage return (`\r`), which is a different character. Use "newline-separated" or "one ID per line."
- **Tabs vs spaces.** PEP 8 recommends 4 spaces. Tabs are a legitimate choice if you use them consistently. Even so, consider running a formatter (`ruff format` or `black`) so you never have to think about it, and so your code matches what you'll read elsewhere.
- **Missing newline at end of file** in `day1b.py`. Your uncommitted edit fixed it in `day1a.py`. Most editors can add it on save automatically.
- **A default filename** saves typing: `parser.add_argument("filename", nargs="?", default="input.txt")`.
- **Label your output.** For example, `print(f"Part 1: {answer}")` instead of `Mult = ...`. When one script prints both parts, you'll want to know which is which.
- **Type hints** on the `parse`/`part1`/`part2` signatures are optional, but they make clear what each function expects and returns. They're especially useful once inputs become grids or graphs.

---

## 6. Workflow and repo habits

- **Commit after each day, or each part.** "Initial commit, after Days 1 & 2" bundles everything together. Small commits let you `git diff` your Part 1 against Part 2, which shows clearly what changed in your thinking.
- **A tiny shared helper module** can save effort later, for example `aoc_utils.py` with `read_input()`, `ints(line)` and grid helpers. Wait until you've written the same few lines three times before extracting them.
- **Afterwards, compare with other solutions.** Once you have both stars, reading a few solutions on the AoC subreddit's daily megathread is one of the best ways to pick up new idioms. You'll often find a standard-library tool you didn't know about.

---

## Suggested focus for the next few days

1. Write **one file per day** with `parse` / `part1` / `part2` / `main`.
2. **Assert the example answers** before printing the real ones.
3. Use the **standard library** (`Counter`, `defaultdict`, `math.prod`, `itertools`) before reaching for pandas.
4. When the puzzle text assumes something about the input ("the three most common"), **check that assumption** with an assert.

Overall this is clean, working code. These suggestions are about making it easier to change, test and trust as the puzzles get harder. Good luck with the rest of the calendar!
