# Python Programming — A-CUBE

Your working repository for this course. Everything you write lives here, and
everything here goes to GitHub.

From day one you work the way a junior developer works: you write code, you
commit it with a message that says what you did, and you push it where it can be
reviewed. That habit matters as much as the Python.

---

## Every class, without exception

Open the terminal in VS Code (`Ctrl` + `` ` ``) and run these four lines. First
thing when you sit down, last thing before you leave.

```bash
git pull
git add .
git commit -m "what I did today"
git push
```

When you are unsure what state you are in, run `git status`. It changes nothing
and it always tells you the truth.

**Pull before you start, push before you leave.** Nearly every Git problem a
beginner has comes from skipping the pull.

When your instructor releases a new chapter, one extra command brings it in
without touching your work:

```bash
git pull upstream main
```

Read **[WORKFLOW.md](WORKFLOW.md)** once to understand why there are two
remotes. It also tells you the single command to run if a pull ever goes
wrong.

---

## What is in this folder

| Folder | What it holds |
|---|---|
| `book/` | Chapter PDFs. Read before class, refer to after. |
| `drills/` | Tier 1 — small tasks that build muscle memory. You edit these files directly. |
| `practice/` | Tier 2 — exercise sets. Small realistic problems. |
| `scripts/` | Programs you run from the terminal. |
| `projects/` | Tier 3 — the full builds. |
| `datasets/` | Data files that later chapters read and write. |
| `notes/` | Yours. Class notes, and `errors.md`. |

**Do not rename or move these folders,** and do not rename the functions inside
a drill file. The scoring runner finds things by their exact names — a renamed
`d07` is reported as not written yet no matter how correct your code is.

---

## How to run things

```bash
python drills/02_numbers_drills.py     # score a drill set
python scripts/hello.py                # run any program
```

On Windows, if `python` does not work, use `py -3.12` instead.

---

## Progress

Track your own progress in **`notes/progress.md`**. That file is yours — it never
clashes when you pull new class material.

---

## When you are stuck

1. **Read the last line of the error first.** Not the first line — the last. It
   names what went wrong.
2. **Re-read the book section** the exercise points to.
3. **Print what you think you have.** Nine times out of ten your code is fine
   and your belief about a value is wrong. `print(type(x))` settles most of it.
4. **Fifteen minutes, then stop.** Write the question down and bring it to
   class. Struggling for fifteen minutes is studying. Struggling silently for
   two hours is just suffering.

Add every error you hit to `notes/errors.md` with what fixed it. By week three
you will be answering your own questions from that file.

---

## Two rules about what you commit

- **Never commit passwords, API keys, or anything private.** Once pushed, treat
  it as public forever — deleting the file later does not remove it from the
  history.
- **Nothing over 100 MB.** GitHub rejects it outright. If a dataset is that
  large, ask before pushing.

The `.gitignore` file already handles caches, virtual environments and editor
junk. Leave it alone.
