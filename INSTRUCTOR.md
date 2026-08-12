# Instructor notes

**Delete this file before handing the repository to students.**

## Adding a chapter

1. Drop the chapter PDF into `book/`.
2. Copy `drills/_template_drills.py` to `drills/NN_topic_drills.py`.
3. Write the drill functions with `...` bodies and one clear docstring each.
4. Fill in `CHECKS` with the expected answers.
5. Verify it before class — write the solutions in a scratch copy and confirm
   it prints `All drills clear`, then delete the scratch copy.
6. Add the row to the Progress table in `README.md`.

## Writing good drills

- One thing per drill, answerable in one to three lines.
- The docstring must be unambiguous. If a student can produce a defensible
  answer that fails the check, the docstring is the bug.
- When a drill takes arguments, state a worked example in the docstring —
  `d17(590) should give 619.5`.
- Aim for 20–40 per chapter. The typing is the point.

## How CHECKS works

```python
("d01", (),       13)      # calls d01()
("d17", (590,),   619.5)   # calls d17(590)
("d21", (2, 3),   8)       # calls d21(2, 3)
```

Floats compare with a tolerance of 1e-9, so answers affected by binary floating
point still pass. A drill that returns `None` is reported as "not written yet"
rather than wrong — so never make `None` the expected answer.

## Distributing to students

Make this a **template repository** in GitHub settings, or attach it as the
starter repo in GitHub Classroom. Either way each student gets their own copy
that you can read.

Freeze drill files before a cohort starts. Once students have edited them, any
correction you push will collide with their work — ship fixes as a note rather
than editing files they now own.

## Reviewing

The commit log is your attendance-of-effort. Whoever has not pushed since
Monday is the person to sit next to on Wednesday.

---

## THE ONE RULE: append-only after release

Once students have pulled a file, **never edit it again**. Add new files freely
— those merge silently. Editing a released file causes a merge conflict in
every student's copy, and conflict markers inside a beginner's Python file is
the single worst experience you can hand them in week two.

Tested, so you know it is real:

| You do | Student runs `git pull upstream main` | Result |
|---|---|---|
| Add `book/ch03.pdf` and `drills/03_strings_drills.py` | Clean merge, their work untouched | fine |
| Fix one word in a docstring in `02_numbers_drills.py` | **CONFLICT**, markers inside their file | bad |

So: **proofread and test drill files before you push them.** Write the solutions
into a scratch copy, confirm `All drills clear`, delete the scratch copy, then
push. After that the file is frozen for the cohort.

If a released drill genuinely must change:

- **Small error** — announce it verbally, and fix it in the next cohort.
- **Real error** — ship a *new* file, e.g. `drills/02_numbers_drills_v2.py`, and
  tell students to use that one. Adding a file is always safe.

Never edit `README.md` mid-course either, if students might have touched it.
That is why the progress checklist lives in `notes/progress.md`, which they own
and you never write to.

## Distribution

Recommended: students clone yours, then repoint `origin` to their own repo. Full
steps are in `WORKFLOW.md`. This gives clean pulls forever, and lets student
repos be private if you want them private.

Do **not** use GitHub's "Use this template" button if you want students to pull
updates. Template-generated repos have no shared history with yours, so
`git pull upstream main` treats every file as new and conflicts on all of them.

A fork also works and is one click, but forks of a public repo are public and
visible to the whole class.

If you have a GitHub organisation, GitHub Classroom automates all of this and
gives you read access to every student repo automatically.

## Collecting work

You do not need students to push anything to you. Their repos are theirs; you
read them. Keep a text file of their repo URLs, or use the fork list, or let
Classroom track it.

If you want line-level comments, have them open a pull request in their **own**
repo later in the course — it never touches yours.
