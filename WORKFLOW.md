# How this repository works

You have **your own** repository. Your instructor has **theirs**. Your work goes
to yours and never to theirs, and new class material flows one way — from theirs
to yours.

```
   instructor's repo  ──── you pull from it ───▶   your laptop  ──── you push ───▶  your repo
      (upstream)                                                                     (origin)
      read only for you                                                              yours alone
```

Two names to know:

| Name | What it is | You can |
|---|---|---|
| `origin` | **Your** repository on GitHub | pull and push |
| `upstream` | Your **instructor's** repository | pull only |

You cannot push to `upstream` — you do not have permission, so you cannot break
it by accident. Your classmates never see your work unless you show them.

---

## One-time setup

Do this once, with your instructor in the room. Replace the instructor URL with
the real one and `your-name` with your GitHub username.

```bash
git clone https://github.com/Manoj-TS/python-course.git
cd python-course
git remote rename origin upstream
gh repo create python-course --private --source=. --remote=origin --push
```

Line by line: clone the instructor's repo, step into it, rename the connection
to their repo `upstream`, then create your own repo on GitHub and make it
`origin`.

Check it worked:

```bash
git remote -v
```

You should see `origin` pointing at **your** username and `upstream` pointing at
your instructor's. If `origin` says the instructor's name, stop and ask.

---

## Every class

```bash
git pull            # get your own latest, in case you worked elsewhere
git add .
git commit -m "what I did today"
git push            # goes to YOUR repo
```

Nothing changes about this. `git pull` and `git push` with no extra words always
mean your own repository.

---

## When the instructor adds new material

New chapter PDF, new drill file, new dataset. One command:

```bash
git pull upstream main
```

Your work is not touched. Git adds the new files alongside everything you have
written and keeps your changes exactly as they were. Then push so your repo has
them too:

```bash
git push
```

Make it shorter if you like — set this up once and then just type `git getclass`:

```bash
git config --global alias.getclass "pull upstream main"
```

---

## Do I need branches?

**No.** Branches solve a different problem — several people working on the same
file at the same time. Here, you are the only person editing your files. Stay on
`main` for now. Branches arrive later in the course, when you start opening pull
requests.

---

## If a pull ever goes wrong

Very rarely, a pull will stop and say **CONFLICT**, and you will see lines like
`<<<<<<<` inside one of your files. This means Git found changes in the same
place from two directions and will not guess which you meant.

Do not try to fix it yourself, and do not delete anything. Run:

```bash
git merge --abort
```

That puts everything back exactly as it was, with all your work intact. Then
tell your instructor. It takes them thirty seconds and it is their problem, not
yours.

---

## Who owns what

| Folder | Owner | Meaning |
|---|---|---|
| `book/` | Instructor | Chapter PDFs arrive here. Read them, do not edit them. |
| `drills/` | Instructor ships, **you fill in** | You edit these directly. |
| `datasets/` | Instructor | Data files for later chapters. |
| `practice/` | You | Your exercise answers. |
| `scripts/` | You | Your terminal programs. |
| `projects/` | You | Your builds. |
| `notes/` | You | Your notes, `errors.md`, `progress.md`. |

Track your chapter progress in `notes/progress.md`, not in `README.md`. The
README belongs to the instructor and gets replaced when they update it.
