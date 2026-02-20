# Graphite Workshop: Stacked PRs

Learn how to use [Graphite](https://graphite.dev) to create, manage, and land stacked pull requests.

## Prerequisites

- Git installed and configured
- GitHub account with a repo you can push to
- Graphite CLI installed: `brew install withgraphite/tap/graphite`
- Authenticated: `gt auth --token <github-pat>`
- A repo initialized with `gt init` (run once per repo)

## What Are Stacked PRs?

Instead of one massive PR, you break work into small, reviewable, dependent PRs that "stack" on top of each other:

```
main
 └── mf/add-models   (PR #1: data model)
      └── mf/add-api   (PR #2: API, depends on models)
           └── mf/add-tests   (PR #3: tests, depends on API)
                └── mf/add-docs   (PR #4: docs, depends on tests)
```

Each PR is small and focused. Reviewers can review each one independently. Graphite manages the dependencies for you.

---

## Demo Walkthrough

We'll build a simple Task Tracker app across 4 stacked PRs.

### Setup: Initialize the repo

```bash
mkdir task-tracker && cd task-tracker
git init
gt init

# Copy step-1-base/app.py into the repo
cp <workshop>/demo/step-1-base/app.py .
git add app.py
git commit -m "Initial app"
git remote add origin <your-github-repo>
git push -u origin main
```

---

### Step 1: `gt create` - Create the first branch in the stack

`gt create` creates a new branch off your current branch and tracks it in Graphite's stack.

```bash
# Copy the models file
cp <workshop>/demo/step-2-add-models/models.py .

git add models.py
gt create mf/add-models -m "Add task model with priority and status"
```

**What happened:**
- Created branch `mf/add-models` off `main`
- Committed your staged changes
- Graphite knows this branch's parent is `main`

**Useful flags:**
- `-a` / `--all`: Stage all changes before committing
- `-m "msg"`: Commit message
- `--no-edit`: Skip the editor, use the message as-is

---

### Step 2: `gt create` again - Stack another PR on top

```bash
# Copy the API file
cp <workshop>/demo/step-3-add-api/api.py .

git add api.py
gt create mf/add-api -m "Add REST API for task operations"
```

Now your stack looks like:
```
main → mf/add-models → mf/add-api
```

---

### Step 3: Continue stacking

```bash
# Tests
cp <workshop>/demo/step-4-add-tests/test_api.py .
git add test_api.py
gt create mf/add-tests -m "Add tests for task API"

# Docs
cp <workshop>/demo/step-5-add-docs/API_DOCS.md .
git add API_DOCS.md
gt create mf/add-docs -m "Add API documentation"
```

Full stack:
```
main → mf/add-models → mf/add-api → mf/add-tests → mf/add-docs
```

---

### Step 4: `gt log` - Visualize your stack

```bash
gt log short   # compact view
gt log         # detailed view
```

This shows your full stack with branch names, commit messages, and PR status.

---

### Step 5: `gt submit` - Push & create PRs for the entire stack

```bash
gt submit
```

**What this does:**
- Pushes all branches in the stack to the remote
- Creates a GitHub PR for each branch
- Sets the correct base branch for each PR (so `mf/add-api` targets `mf/add-models`, not `main`)
- Adds a stack description to each PR body

**Useful flags:**
- `--no-edit`: Don't open editor for PR titles/bodies
- `--draft`: Create PRs as drafts
- `--stack`: Submit the full stack (default behavior)

---

### Step 6: `gt track` - Adopt an existing branch into Graphite

If you (or a teammate) created a branch with plain `git`, you can bring it into a stack:

```bash
git checkout -b mf/hotfix
# ... make changes ...
git commit -m "Quick fix"

gt track      # Graphite will ask which branch is the parent
```

Now the branch is managed by Graphite and can be submitted, restacked, etc.

---

### Step 7: `gt restack` - Rebase your stack after changes

If you amend a commit or the base branch changes, the stack gets out of sync. `gt restack` fixes it:

```bash
# Go back to the models branch and make a change
gt checkout mf/add-models
echo "# Updated model" >> models.py
gt modify -a -m "Update task model"

# Now the branches above are out of date — restack them
gt restack
```

**What this does:**
- Rebases each branch in the stack onto its parent
- Resolves the chain: `main → models → api → tests → docs`
- You may need to resolve merge conflicts along the way

---

### Step 8: `gt sync` - Sync with remote

```bash
gt sync
```

**What this does:**
- Fetches latest from remote
- Rebases your stack on the latest `main`
- Cleans up branches whose PRs have been merged
- Essentially: `git fetch` + `gt restack` + branch cleanup

---

## Other Useful Commands

| Command | Description |
|---------|-------------|
| `gt checkout <branch>` | Switch to a branch in the stack |
| `gt top` / `gt bottom` | Jump to top/bottom of current stack |
| `gt up` / `gt down` | Move up/down one branch in the stack |
| `gt modify` | Amend the current branch's commit |
| `gt log short` | Compact view of the stack |
| `gt branch` | List all Graphite-tracked branches |
| `gt repo sync` | Sync repo metadata |
| `gt dash` | Open the Graphite dashboard in browser |
| `gt info` | Show info about current branch |

---

## Workflow Summary

```
1. gt create branch-name -m "message"     # Create stacked branches
2. gt create next-branch -m "message"     # Keep stacking
3. gt submit                               # Push + create all PRs
4. (reviewers give feedback)
5. gt modify -a -m "Address feedback"      # Amend a branch
6. gt restack                              # Rebase the stack
7. gt submit                               # Update PRs
8. (PRs get merged top-down or bottom-up)
9. gt sync                                 # Clean up merged branches
```

## Tips

- **Small PRs land faster.** Aim for < 200 lines per PR.
- **Name branches consistently.** Use a prefix like `mf/` (your initials).
- **Use `gt log short` often** to stay oriented in your stack.
- **Merge bottom-up** when possible — merge the base PR first, then sync.
- **Don't be afraid to restack.** It's just rebasing with guardrails.
