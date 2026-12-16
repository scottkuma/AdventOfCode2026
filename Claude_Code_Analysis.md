
## What is this?

Every year I do the Advent of Code (http://adventofcode.com)...or at least I try to until I get bored.  I always have issues with scaling, and trying to find better ways to program...but aside from going to reddit and posting my code, I don't have a good way of getting critiques on my programming.  Well, now that's all different!

## The Prompt - what you paste into Claude Code:


Run `claude` from your Advent of Code folder, then paste in everything in the box below. Claude will ask you for the details before it starts.

```
I do Advent of Code each year to improve my programming, and I'd like a code
review of one day's solution.

Before you do anything else, ask me for these, all in one message, and wait
for my answers:
  1. The year and day number of the puzzle.
  2. The folder and/or file names of my solution, example files and input.
  3. The puzzle text. I'll paste it in, including both parts if I've done both.

Then review my solution and give me constructive criticism on:
- efficiency (time/memory, and better data structures or standard-library tools)
- programming style and readability (naming, structure, idioms for my language)
- robustness (hidden assumptions, edge cases, inputs that could silently give
  wrong answers)
- good habits (testing against the puzzle's examples, project layout, git)

Rules:
- Do NOT help me solve this or any other puzzle, and don't give hints about
  later parts or days. Review only.
- Don't rewrite my solution for me. Short snippets showing an idiom are fine.
- Also tell me what I did well, so I know what to keep doing.
- Run my code on the puzzle's examples and on my input, so your comments are
  based on what it actually does.
- Rank the suggestions so I know what matters most.
- Save the review as a Markdown file in the same folder as that day's
  solution, named AoC<year>_Day<NN>_Review.md, with the day as two digits
  (for example AoC2026_Day03_Review.md). If that file already exists, don't
  overwrite it: add _v2, _v3 and so on (for example AoC2026_Day03_Review_v2.md).
- When you're done, give me a short summary and the file's full path.
```

## Making it a skill (so you don't have to paste anything)

Pasting the prompt every day gets old. Claude Code can save a prompt like this as a **skill**: a file Claude Code loads when it starts. After that, you just type `/aoc-review` in Claude Code, or `/aoc-review 3` to skip the question about which day.

### 1. Choose where the skill lives

| Location | Who gets it |
|---|---|
| `~/.claude/skills/aoc-review/SKILL.md` | **You, in every project.** This is the best choice for most people. |
| `.claude/skills/aoc-review/SKILL.md` inside your AoC repo | **Anyone who uses that repo**, because it's committed with your code. |

The folder name (`aoc-review`) becomes the command name.

### 2. Create the file

For the personal version, run this in a terminal:

```bash
mkdir -p ~/.claude/skills/aoc-review
touch ~/.claude/skills/aoc-review/SKILL.md
open -e ~/.claude/skills/aoc-review/SKILL.md
```

That creates the folder and an empty `SKILL.md`, and opens it in TextEdit (any text editor works). Paste in everything in the box below and save:

```markdown
---
name: aoc-review
description: Code review of an Advent of Code solution (efficiency, style, robustness, habits) without helping solve the puzzle. Saves the review as a Markdown file in the day's folder.
disable-model-invocation: true
---

I do Advent of Code each year to improve my programming, and I'd like a code
review of one day's solution.

If I typed a day number after the command, it's here: $ARGUMENTS

Before you do anything else, ask me for whichever of these you don't already
have, all in one message, and wait for my answers:
  1. The year and day number of the puzzle.
  2. The folder and/or file names of my solution, example files and input.
  3. The puzzle text. I'll paste it in, including both parts if I've done both.

Then review my solution and give me constructive criticism on:
- efficiency (time/memory, and better data structures or standard-library tools)
- programming style and readability (naming, structure, idioms for my language)
- robustness (hidden assumptions, edge cases, inputs that could silently give
  wrong answers)
- good habits (testing against the puzzle's examples, project layout, git)

Rules:
- Do NOT help me solve this or any other puzzle, and don't give hints about
  later parts or days. Review only.
- Don't rewrite my solution for me. Short snippets showing an idiom are fine.
- Also tell me what I did well, so I know what to keep doing.
- Run my code on the puzzle's examples and on my input, so your comments are
  based on what it actually does.
- Rank the suggestions so I know what matters most.
- Save the review as a Markdown file in the same folder as that day's
  solution, named AoC<year>_Day<NN>_Review.md, with the day as two digits
  (for example AoC2026_Day03_Review.md). If that file already exists, don't
  overwrite it: add _v2, _v3 and so on (for example AoC2026_Day03_Review_v2.md).
- When you're done, give me a short summary and the file's full path.
```

What the extra parts do:

- **The block between the `---` lines** tells Claude Code about the skill. `name` is the command, and `description` is what you see in the `/` menu.
- **`disable-model-invocation: true`** means the skill runs **only when you type the command.** Without it, Claude could decide to run a review on its own, for example while you're just asking a quick question about your code.
- **`$ARGUMENTS`** is replaced by whatever you type after the command. Typing `/aoc-review 3` fills in the day, so Claude only asks for the rest.

### 3. Use it

1. Start a new Claude Code session (`claude`) from your Advent of Code folder. Skills are loaded when a session starts.
2. Type `/aoc-review` (or `/aoc-review 3`) and press Enter.
3. Answer Claude's questions and paste in the puzzle text.

If the command doesn't show up in the `/` menu, check that the file is named exactly `SKILL.md` (in capitals) and that it's inside a folder in `skills/`, not directly in `skills/`.

### 4. Changing it later

Edit `SKILL.md` and start a new session. If you keep the skill in your repo (`.claude/skills/...`), commit the change like any other file, so friends who use your repo get the update too.
