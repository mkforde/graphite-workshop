---
marp: true
theme: default
paginate: true
backgroundColor: #1a1a2e
color: #eee
style: |
  section {
    font-family: 'SF Mono', 'Fira Code', monospace;
  }
  h1, h2 {
    color: #e94560;
  }
  code {
    background: #16213e;
    color: #0f3460;
  }
  pre code {
    color: #eee;
  }
  a {
    color: #e94560;
  }
---

# Stacked PRs with Graphite

**Stop shipping 1000-line PRs.**

---

## The Problem

- Big PRs sit in review for days
- Reviewers skim instead of reading
- You're blocked waiting for approval
- Merge conflicts pile up

---

## The Solution: Stacked PRs

Break one big change into small, dependent PRs:

```
main
 └── add-models     ← reviewable on its own
      └── add-api   ← builds on models
           └── add-tests
                └── add-docs
```

Each PR is **small, focused, and reviewable**.

---

## Why Graphite?

Git can do stacking, but it's painful:

- Manual `--onto` rebases
- Setting PR base branches by hand
- Losing track of what depends on what

Graphite automates all of it.

---

## Core Commands

| Command | What it does |
|---|---|
| `gt create` | New branch in the stack |
| `gt submit` | Push all + create PRs |
| `gt restack` | Rebase the stack |
| `gt sync` | Fetch + restack + cleanup |
| `gt track` | Adopt a git branch |
| `gt modify` | Amend current branch |

---

## Demo: Building a Stack

We'll create a **Task Tracker** in 4 stacked PRs:

1. **Data model** - Task with priority & status
2. **API** - CRUD operations
3. **Tests** - Verify the API
4. **Docs** - API documentation

---

## `gt create` - Start Stacking

```bash
# First branch
git add models.py
gt create mf/add-models -m "Add task model"

# Stack another on top
git add api.py
gt create mf/add-api -m "Add REST API"
```

Each branch knows its parent.

---

## `gt log` - See the Stack

```bash
gt log short
```

```
  mf/add-docs
  mf/add-tests
  mf/add-api
  mf/add-models
◉ main
```

---

## `gt submit` - Ship It

```bash
gt submit
```

- Pushes every branch
- Creates a PR for each
- Sets correct base branches
- Adds stack overview to PR body

---

## `gt restack` - Fix the Chain

Made a change to a branch mid-stack?

```bash
gt checkout mf/add-models
gt modify -a -m "Update model"
gt restack   # rebases everything above
```

---

## `gt sync` - Stay Up to Date

```bash
gt sync
```

- Fetches from remote
- Rebases onto latest main
- Deletes branches for merged PRs

---

## `gt track` - Adopt Existing Branches

Have a branch made with plain git?

```bash
gt track
# Graphite asks: what's the parent branch?
```

Now it's part of the stack.

---

## Navigation

```bash
gt up          # move up the stack
gt down        # move down the stack
gt top         # jump to top
gt bottom      # jump to bottom
gt checkout mf/add-api
```

---

## The Workflow

```
create → create → create → submit
         ↓ (feedback)
      modify → restack → submit
         ↓ (merged)
           sync
```

---

## Tips

- **< 200 lines per PR** - reviewers will thank you
- **Name branches with a prefix** - `mf/feature-name`
- **Merge bottom-up** - base PR first, then sync
- **`gt log short` is your friend**
- **Don't fear restacking** - it's just rebasing with guardrails

---

## Resources

- [graphite.dev/docs](https://graphite.dev/docs)
- [graphite.dev/docs/cli](https://graphite.dev/docs/cli)
- `gt --help` / `gt <command> --help`

**README in this repo has the full walkthrough.**

---

# Let's Build a Stack

<!-- Live demo time -->
