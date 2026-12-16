# Advent of Code 2026, Day 2: Code Review

**Files reviewed:** `Day2/day2a.py`, `Day2/day2b.py` (your originals), plus `test1.txt` and `test2.txt`
**Scope:** efficiency, style and habits, as with Day 1. *Updated after you sent the puzzle text:* see section 0 for how the code does against the puzzle's own examples.

---

## 0. Checked against the puzzle's examples

I ran your original scripts on every example in the puzzle text:

| Part | Program | Expected | Your result |
|---|---|---|---|
| 1 | `obbvb` | 16 | 16 ✅ |
| 1 | `roygbv` | 11 | 11 ✅ |
| 1 | `vbgyor` | 30 | 30 ✅ |
| 1 | `vvvvvv` | 35 | 35 ✅ |
| 2 | `rybryb` | 32 (`rrbbyy`) | 32, `rrbbyy` ✅ |
| 2 | `vrvbvg` | 33 (`rvvvbg`) | 33, `rvvvbg` ✅ |
| 2 | `groovyyoyo` | 55 | 55 ✅ |
| 2 | `roygbvroygbvroygbv` | 103 | 103 ✅ |

All eight pass, including the rearranged order for the two Part 2 examples that show one. Your approach is a direct translation of the puzzle's rules, which is the right call here: the puzzle *tells* you the strategy for Part 2 ("always get the instruction that would cause it to move the furthest"), so there's no cleverer method you missed.

Some observations now that I can see the puzzle:

- **Your `"^"` marker mirrors the puzzle's own diagram.** Modeling the code on how the puzzle explains itself is a good instinct. It makes the code easy to check against the text.
- **You already had two of the examples as files.** `test2.txt` (`vvvvvv`) is a Part 1 example, and `test1.txt` (`roygbvroygbvroygbv`) is a Part 2 example. What's missing is the *expected answers* in code. The puzzle gives you eight examples with answers, which makes eight ready-made asserts (see section 7).
- **`test1.txt` is only a Part 2 example.** Running `day2a.py` on it gives 23, but the puzzle gives no Part 1 answer for that program. A test with no expected answer doesn't verify anything, so label your example files by part.
- **Ties, the Day 1 lesson, revisited.** In Part 2, "move the furthest" could be ambiguous if two colors were the same distance away. Here that can't happen: the six colors are always at six *different* distances (1 through 6), so the greedy choice is always unique. Checking that, and finding the assumption holds, is the same habit as Day 1. Sometimes the answer is "this one's safe, and here's why."
- **`y` doesn't appear in your input at all** (it contains only `b g o r v`). That's harmless, but it's a reminder that the examples can cover cases your real input doesn't, and the reverse is also true.

---

## The short version

Both scripts run cleanly on your test files and your input. Several Day 1 points come up again: top-level code, near-copy `a`/`b` files, and no automatic check of the answers. You already know how to fix those from your Day 1 refactor, so this review spends more time on what's new in Day 2:

1. **`str.find()` returning -1 can fail silently** and give a wrong answer without any error.
2. **Debug output swamps the answer.** Part 2 prints **12,856 lines** for your input.
3. **Part 1 never prints a clearly labeled final answer.** It only appears as the last line of the debug output.
4. **The magic string `"roygbv"` appears in four places.**

---

## What you did well

- **You can see yourself improving between Part 1 and Part 2.** `add_seq()` in `day2a.py` was a one-line wrapper around `+`, with the real loop left outside it. In `day2b.py` you replaced it with `fill_out_waypoints()`, which moves the loop *into* the function so the function does a complete job. That's exactly the right direction.
- **You made your own test files** (`test1.txt`, `test2.txt`). `vvvvvv` in particular is a good edge case: it repeats the same color, which is the case most likely to break things. Building tests like that is an excellent habit.
- **Your comments explain why, not what.** For example: "set the current position to "^" to eliminate it from "find" contention". Without it, a reader would have to work out why the `"^"` is there.
- **You pass `encoding="utf-8"` explicitly** when reading the file. That's good practice that many people skip.
- **Your `argparse` help text is specific** ("Path to the robot's program file") rather than generic.
- **`program.pop(program.index(...))`** is a neat way to remove one specific occurrence from a list.

---

## 1. The silent bug waiting to happen: `find()` returns -1

`str.find()` returns **-1** when it can't find what you asked for. It doesn't raise an error. Follow what would happen if a character in the program isn't in `"roygbv"`, for example a stray character or a capital letter:

| Line (`day2a.py`) | What happens when `find` returns -1 |
|---|---|
| `next_dist = waypoints.find(n)` | `next_dist = -1` |
| `pos += next_dist` | `pos` goes *backwards* by 1 |
| `dist_traveled += abs(next_dist)` | `abs(-1)` adds **1** to the distance, so the error is hidden |
| `waypoints = waypoints[next_dist:]` | `waypoints[-1:]` keeps only the last character |

The script would finish normally and print a wrong number. Your input happens to contain only valid colors, so it didn't bite. This is the most dangerous kind of bug, though: it doesn't crash, it just gives a wrong answer.

There are two ways to fix it:

- **Use `.index()` instead of `.find()`.** It does the same search but raises `ValueError` when the item is missing, so a bad input crashes loudly instead of quietly giving a wrong answer.
- **Or assert your assumption.** For example, assert `next_dist > 0`. This is the "state your assumptions" habit from Day 1.

**A related point about `abs()`:** with valid input, `next_dist` is always positive, so `abs()` never changes anything. It does suggest to a reader that negative distances are possible, which raises the question "when does this go backwards?" Code that guards against something that can't happen is a sign that an assumption isn't stated anywhere.

`day2b.py` has the same exposure in `dist_to_c = waypoints.find(c)`. There, a -1 would never beat `max_dist = 0`. If no color is found at all, `max_color` stays `""`, and `program.index("")` crashes with a confusing error message.

---

## 2. Debug output: keep it, but make it switchable

| Run | Lines printed |
|---|---|
| `day2a.py input.txt` | 5,959 |
| `day2b.py input.txt` | 12,856 |

Tracing every step is a great way to *develop* a solution, and your trace output is well labeled. The problems come afterwards:

- **The answer is hard to find** among thousands of lines.
- **Printing is slow.** On larger inputs, printing to the terminal often takes longer than the actual computation.
- **Deleting the prints loses them.** The next time something breaks, you'd have to add them back.

Here are three options, from simplest to most capable:

1. **A `--verbose` flag.** Add `parser.add_argument("-v", "--verbose", action="store_true")`, then use `if args.verbose: print(...)`. Inside functions, pass `verbose` in as a parameter.
2. **A tiny helper.** Write `def debug(*a): if VERBOSE: print(*a)`, then call `debug(...)` wherever you currently call `print(...)` for tracing.
3. **The `logging` module.** Use `logging.debug(...)` for the trace and `logging.basicConfig(level=...)` to switch it on and off. It's more setup, but it's the standard tool, and you'll see it in professional code.

A common middle ground is to print the trace only when running the small test files.

---

## 3. Part 1 has no final answer line

`day2a.py` ends with the loop. The answer is only visible because the last debug line happens to be `Pos = 3883, Dist = 3883`. If you remove the debug prints, the script prints nothing at all. `day2b.py` does this well (`Final Distance: ...`), so this is just Part 1 catching up.

This also fixes itself once you use the Day 1 layout: `part1()` *returns* the distance, and `main()` prints `Part 1: ...`.

---

## 4. The magic string `"roygbv"` appears four times

In `day2a.py`, it's the default parameter of `add_seq()` and the global `seq`. In `day2b.py`, it's the default parameter of `fill_out_waypoints()`, the global `seq`, *and* the explicit argument in `fill_out_waypoints(waypoints, "roygbv")`.

If the sequence ever changed, you'd have to update it in every place, and missing one would cause a subtle bug. The usual fix is **one module-level constant**:

```python
TRACK = "roygbv"
```

All-caps tells readers "this never changes." Then refer to `TRACK` everywhere. In `day2b.py`, `seq` is defined but never used; `len(seq_to_add)` inside the function is what actually gets used.

---

## 5. Efficiency

None of these matter for your input size, since both scripts finish quickly. They're the habits that matter once inputs reach 10⁵–10⁶ items, which AoC often does later in the month.

- **Rebuilding strings in a loop.** Each step does `"^" + waypoints[1:]`, `waypoints[next_dist:]` and possibly `out_str + seq_to_add`. Python strings are immutable, so each of those builds a brand-new string. It's cheap here because the string stays short (about 7–12 characters), so this is fine. Still, it's worth knowing why it's cheap.
- **Arithmetic can replace a simulation.** The track is a fixed repeating cycle, so "how far to the next X?" can be worked out from *where X sits in the cycle* and *where you are in the cycle*, using the `%` (modulo) operator, without building or slicing any strings. Since you've already solved it, try working this out as an exercise: it's a very common AoC pattern for anything that repeats or wraps around. Watch the edge case your `"^"` trick handles, where the target is the color you're standing on.
- **`Counter(program)` is rebuilt on every iteration** in `day2b.py`. That's a full pass over the remaining program on every step, which makes the whole run quadratic (O(n²)). You also only use its *keys*, never the counts, so `set(program)` would do. Better still, build the counts once before the loop and decrement as you go, removing a color when its count reaches 0. That makes each step constant-time.
- **`program.pop(program.index(max_color))`** is also O(n) per step, because it searches and then shifts the list. Combined with the counts suggestion above, you may find you don't need the list at all, only the counts plus the execution order.

---

## 6. Smaller Python points

- **`str(waypoints[0])`:** indexing a string already gives a string, so `str()` does nothing.
- **`while len(program) > 0:`:** the Pythonic form is `while program:`, because empty lists are "falsy."
- **Nested quotes in an f-string.** `f"Program As Executed: {"".join(program_as_executed)}"` reuses `"` inside an f-string that's delimited by `"`. That's only legal in **Python 3.12 and later**. You're on 3.15, so it works, but it's a `SyntaxError` on older versions and on many machines you might share code with. Using the other quote type inside is portable: `f"... {''.join(...)}"`.
- **`pos` is calculated but never used** in either file. Either print it as part of the trace or remove it. Unused variables make readers wonder what they're for.
- **`curr_waypoint` is only used for printing.** That's fine, but in a refactor it belongs inside the debug output.
- **The `# ** START HERE` comment.** It reads like a note to yourself from mid-session. Leftover markers like this are worth cleaning up before you commit.
- **`print("\n\n\n","*" * 10,"\n\n")`.** `print` puts spaces between its arguments, so you get odd leading spaces on those lines. An f-string gives you exact control.
- **Test file names.** Day 1 used `example.txt`, while Day 2 uses `test1.txt` and `test2.txt`. Picking one convention makes a shared helper possible later. Also, `test2.txt` is 7 bytes for 6 characters, which means it ends with a newline. That's fine, and your `.strip()` handles it. That `.strip()` is earning its keep!
- **The Day 1 items apply again:** tabs vs. spaces, top-level code instead of `main()`, near-copy `a`/`b` files, and no asserts.

---

## 7. For your refactor

Following the Day 1 pattern:

1. **Write `parse`, `part1`, `part2` and `main`**, with a `TRACK` constant at the top.
2. **Turn the puzzle's eight examples into assertions.** They're short enough to put straight in the code as strings, with no files needed. A dictionary works well, for example `PART1_EXAMPLES = {"obbvb": 16, "roygbv": 11, ...}`. Then loop over it with one `assert`, and do the same for Part 2. Put the program in the assert message so a failure tells you *which* example broke.
3. **Replace `.find()` with `.index()`**, or assert that the result is positive.
4. **Put the trace output behind a `verbose` switch.**
5. **Stretch goal:** try the modulo version of the "distance to next color" calculation as a separate helper. Then assert that it gives the same results as your string version on all your test files. Checking a new implementation against an old, trusted one is a real-world technique called **differential testing**, and your kept `a`/`b` files are perfect for it.

Overall: Part 2 is clearly more thoughtful than Part 1 (the better helper function, the clearer comments, the labeled final answer), so you're already improving between parts on the same day. Good luck with the refactor!
