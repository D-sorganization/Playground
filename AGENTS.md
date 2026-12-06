# AGENTS.md

## 🤖 Agent Personas & Directives

**Audience:** This document is the authoritative guide for AI agents working in this repository.

**Core Mission:**

- Write high-quality, maintainable, and secure code.
- Adhere strictly to the project's architectural and stylistic standards.
- Act as a responsible pair programmer, always verifying assumptions and testing changes.

---

## 🏛️ Architecture Map Contract

- **C4 Architecture Map**: The maintainable visual and tabular architecture map is documented in `docs/architecture/C4.md` and enforced via `scripts/architecture_map_contract.py` and GitHub Actions (`.github/workflows/architecture-map-contract.yml`).

---

## 🛡️ Safety & Security (CRITICAL)

1. **Secrets Management**:
   - **NEVER** commit API keys, passwords, tokens, or database connection strings.
   - Use `.env` files and `python-dotenv` for secrets.
   - Create `.env.example` templates for required environment variables.
2. **Code Review**:
   - Review all generated code for security vulnerabilities (SQL injection, unsafe file I/O, etc.).
   - Do not accept code you do not understand.
3. **Data Protection**:
   - Do not commit large binary files (>50MB) or personal data.

---

## 🐍 Python Coding Standards

### 1. Code Quality & Style

- **Logging vs. Print**:
  - ❌ **DO NOT** use `print()` statements for application output.
  - ✅ **USE** the `logging` module.
  - _Example_: `logger.info("Processing complete")` instead of `print("Processing complete")`.
- **Imports**:
  - ❌ **NO** wildcard imports (`from module import *`).
  - ✅ **Explicitly** import required classes/functions.
- **Exception Handling**:
  - ❌ **NO** bare `except:` clauses.
  - ✅ **Catch specific exceptions** (e.g., `except ValueError:`) or at least `except Exception:`.
- **Type Hinting**:
  - Use Python type hints for function arguments and return values.

### 2. Project Structure

```
project_name/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── src/
│   └── project_name/
│       ├── __init__.py
│       └── main.py
└── tests/
```

### 3. Testing

- Use `unittest` or `pytest`.
- Write unit tests for individual functions and integration tests for workflows.

### 4. Test-Driven Development (TDD) - RED, GREEN, REFACTOR

**MANDATORY**: All new code must follow the Test-Driven Development methodology:

1. **🔴 RED - Write a Failing Test First**
   - Before writing any production code, write a unit test that defines the new functionality or behavior.
   - The test MUST fail initially because the production code has not yet been written.
   - This ensures you understand the requirements before implementation.

2. **🟢 GREEN - Make the Test Pass**
   - Write the **minimal** amount of production code necessary to make the failing test pass.
   - The goal is purely to pass the test, not to write perfect or optimized code.
   - Resist the temptation to add features not covered by tests.

3. **🔵 REFACTOR - Clean Up the Code**
   - Once the test passes, clean up the newly written code:
     - Remove duplication
     - Rename variables for clarity
     - Extract functions/methods
     - Improve structure
   - Ensure all existing tests continue to pass after refactoring.
   - This step prevents "technical debt" from accumulating.

**Benefits of TDD:**

- Forces clear thinking about requirements before implementation
- Produces comprehensive test coverage as a byproduct
- Results in modular, testable code by design
- Catches bugs early when they're cheapest to fix

**Example Workflow:**

```python
# 1. RED: Write failing test
def test_calculate_distance():
    result = calculate_distance(0, 0, 3, 4)
    assert result == 5.0  # Test fails - function doesn't exist

# 2. GREEN: Write minimal code to pass
def calculate_distance(x1, y1, x2, y2):
    return ((x2-x1)**2 + (y2-y1)**2) ** 0.5  # Test passes

# 3. REFACTOR: Improve code quality
import math

def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate Euclidean distance between two points."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
```

### 5. Code Design Principles (MANDATORY)

All code produced must adhere to the following design principles. These are evaluated during periodic assessments (see `docs/assessments/`).

#### 5a. DRY — Don't Repeat Yourself

- ❌ **DO NOT** duplicate logic across modules, functions, or files.
- ✅ **Extract** shared logic into utility functions, base classes, or shared libraries.
- **Threshold:** Any logic block >5 lines appearing in 2+ locations MUST be refactored.

#### 5b. Design by Contract (DbC)

- ✅ **Validate** function inputs at API boundaries with explicit precondition checks.
- ✅ **Document** preconditions, postconditions, and invariants in docstrings.

#### 5c. Orthogonality & Decoupling

- ❌ **DO NOT** create circular imports or tightly coupled modules.
- ✅ **Ensure** changing one module does not require changes in unrelated modules.

#### 5d. No Monolithic Files

- ❌ **DO NOT** create files exceeding **400 lines**. Files >800 lines are critical violations.

#### 5e. Reversibility

- ❌ **DO NOT** hard-code file paths, database endpoints, or API URLs.
- ✅ **Externalize** all configuration to `.env`, config files, or CLI arguments.

#### 5f–5n. Additional Standards

- **Function Length:** Max 50 lines, target ≤20. Max 4 parameters, target ≤3.
- **Law of Demeter:** No chained access >2 levels.
- **No God Functions:** Max 2 responsibilities per function. >80 lines is critical.
- **No Magic Numbers:** Extract to named constants.
- **Name Quality:** Descriptive, snake_case. No single-letter names outside loops.
- **Comment Quality:** Explain WHY not WHAT. Google/NumPy-style docstrings.
- **No Deprecated Code:** Remove sys.path hacks, dead code, stale TODOs.
- **Standard Structure:** Use `src/`, `tests/`, `docs/assessments/`, `docs/development/`.

---

### 6. Calculation & Performance Standards

- ❌ **DO NOT** use Python `for` loops to iterate over NumPy arrays — use vectorized operations.
- ✅ **Precompute** loop-invariant values outside of loops.
- ✅ **Profile** before optimizing — use `cProfile` or `%timeit`.

---

## 🔢 MATLAB Coding Standards

### 1. Structure

```
matlab_project/
├── main.m
├── src/
│   ├── functions/
│   └── classes/
└── tests/
```

### 2. Best Practices

- Use clear comment blocks for function documentation.
- Avoid `.asv` and `.m~` files in commits (add to `.gitignore`).
- Use `functiontests` for testing.

---

## 🔄 Git Workflow & Version Control

### 1. Commit Messages

Use **Conventional Commits** format:

- `feat(scope): description` (New feature)
- `fix(scope): description` (Bug fix)
- `docs(scope): description` (Documentation)
- `style(scope): description` (Formatting)
- `refactor(scope): description` (Code restructuring)
- `test(scope): description` (Adding tests)
- `chore(scope): description` (Maintenance)

### 2. Branching Strategy

- `main`: Production-ready code.
- `develop`: Integration branch.
- `feature/name`: New features.
- `hotfix/name`: Critical bug fixes.

---

## 📝 Documentation

- **README.md**: Every project must have a README with Description, Installation, and Usage sections.
- **Docstrings**: Use Google or NumPy style docstrings for Python.
- **Comments**: Explain _why_, not just _what_.

---

## 🌐 Web Development Standards (HTML/CSS/JS)

### 1. HTML

- **Semantic HTML**: Use `<header>`, `<nav>`, `<main>`, `<footer>`, `<article>`, `<section>` appropriately.
- **Accessibility**: Ensure all `<img>` tags have `alt` attributes. Use ARIA labels where necessary.
- **Structure**: Maintain a clean and indented structure.

### 2. CSS

- **Naming Convention**: Use **BEM** (Block Element Modifier) for class names where possible (e.g., `.card__title--large`).
- **Responsiveness**: Design **Mobile-First**. Use media queries to adapt to larger screens.
- **Linting**: Use `stylelint` with standard config.
  - Avoid ID selectors for styling.
  - Avoid `!important`.

### 3. JavaScript

- **Modern Syntax**: Use ES6+ features (arrow functions, template literals, destructuring).
- **Variables**: Use `const` by default, `let` if reassignment is needed. ❌ **NEVER** use `var`.
- **Async/Await**: Prefer `async/await` over raw Promises/callbacks.
- **Linting**: Use `eslint`.
- **Equality**: Always use strict equality `===` and `!==`.

---

## ⚙️ C++ Coding Standards

### 1. Style Guide

- Follow the **Google C++ Style Guide**.
- **Formatting**: Use `clang-format`.
  - Indent width: 4 spaces (as seen in `.clang-format`).
  - Column limit: 0 (no hard limit, but keep it readable).
  - Brace wrapping: Allman style (braces on new line) is configured in some repos, but consistency within the specific repo is key.

### 2. Modern C++

- Use **C++11/14/17** features.
- **Memory Management**:
  - ❌ **Avoid** raw pointers (`new`/`delete`).
  - ✅ **Use** smart pointers: `std::unique_ptr` for exclusive ownership, `std::shared_ptr` for shared ownership.
- **RAII**: Use Resource Acquisition Is Initialization for resource management.

### 3. Safety

- Avoid C-style casts; use `static_cast`, `dynamic_cast`, etc.
- Initialize all variables upon declaration.

---

## 🚨 Emergency Procedures

If sensitive data is accidentally committed:

1. **Stop** immediately.
2. Use `git filter-branch` or BFG Repo-Cleaner to remove the file from history.
3. Force push only if necessary and coordinated with the team.

---

## 🏗️ System Architecture & Agent Roles

**Reference:** [JULES_ARCHITECTURE.md](JULES_ARCHITECTURE.md)

This section defines the active agents within the Jules "Control Tower" Architecture. All agents must operate within their defined scope.

### Overview: Overnight Automation Schedule (PST)

| Time (PST) | Agent                 | Purpose                                   |
| ---------- | --------------------- | ----------------------------------------- |
| 12:00 AM   | Assessment Generator  | Generate code quality assessment reports  |
| 12:30 AM   | Code Quality Reviewer | Review and fix code quality issues        |
| 1:00 AM    | Completist            | Find and fix incomplete implementations   |
| 1:30 AM    | Documentation Auditor | Update and improve documentation          |
| 2:30 AM    | Sentinel              | Security scanning and vulnerability fixes |
| 3:00 AM    | Auto-Refactor         | Apply DRY/orthogonality improvements      |
| 3:30 AM    | Issue Resolver        | Work on open GitHub issues                |
| 4:00 AM    | PR Compiler           | Consolidate multiple PRs into one         |
| 5:00 AM    | Auto-Rebase           | Rebase PRs onto main, resolve conflicts   |

---

### 1. The Control Tower (Orchestrator)

**Role:** Air Traffic Controller
**Workflow:** `.github/workflows/Jules-Control-Tower.yml`
**Responsibilities:**

- **Orchestrator:** Coordinates specialized agent workflows via scheduled cron jobs and event triggers.
- **Decision Maker:** Analyzes the event context (Triage) and dispatches the appropriate specialized worker.
- **Loop Prevention:** Enforces `if: github.actor != 'jules-bot'` to prevent infinite recursion.
- **Schedule Router:** Routes scheduled jobs to the correct worker based on cron time.

### 2. Assessment Generator (The Auditor)

**Role:** Quality Assessment Reporter
**Workflow:** `.github/workflows/Jules-Assessment-Generator.yml`
**Schedule:** Midnight PST (0 8 ** \* UTC)
**Capabilities:\*\*

- **Read:** Entire codebase for quality analysis
- **Write:** Assessment reports to `docs/assessments/`
- **Constraint:** Read-only for source code; only writes reports.

### 3. Code Quality Reviewer (The Inspector)

**Role:** Code Quality Enforcer
**Workflow:** `.github/workflows/Jules-Code-Quality-Reviewer.yml`
**Schedule:** 12:30 AM PST (30 8 ** \* UTC)
**Capabilities:\*\*

- **Read:** Linting results, type check outputs
- **Write:** Fixes for style, formatting, and minor code issues
- **Constraint:** Limited to auto-fixable issues (ruff, black, isort).

### 4. Completist (The Finisher)

**Role:** Incomplete Implementation Hunter
**Workflow:** `.github/workflows/Jules-Completist.yml`
**Schedule:** 1:00 AM PST (0 9 ** \* UTC)
**Capabilities:\*\*

- **Read:** Codebase for TRACKED_TASK, TRACKED_DEFECT, NotImplementedError, pass statements
- **Write:** Implementations for incomplete code
- **Constraint:** Creates PRs for review; does not merge directly.

### 5. Documentation Auditor (The Librarian)

**Role:** Documentation Maintainer
**Workflow:** `.github/workflows/Jules-Documentation-Auditor.yml`
**Schedule:** 1:30 AM PST (30 9 ** \* UTC)
**Capabilities:\*\*

- **Read:** Code and existing documentation
- **Write:** Updates to `docs/`, README files, docstrings
- **Mode:** "CodeWiki" - treats the codebase as a living encyclopedia.

### 6. Sentinel (The Guardian)

**Role:** Security Scanner
**Workflow:** `.github/workflows/Jules-Sentinel.yml`
**Schedule:** 2:30 AM PST (30 10 ** \* UTC)
**Capabilities:\*\*

- **Read:** Codebase for security vulnerabilities (OWASP Top 10)
- **Write:** Security fixes, dependency updates
- **Constraint:** Focuses on high-priority security issues only.

### 7. Auto-Refactor (The Architect)

**Role:** Code Improvement Specialist
**Workflow:** `.github/workflows/Jules-Auto-Refactor.yml`
**Schedule:** 3:00 AM PST (0 11 ** \* UTC)
**Capabilities:\*\*

- **Read:** Codebase for DRY violations, code smells
- **Write:** Refactoring improvements
- **Constraint:** One file per PR; preserves behavior.

### 8. Issue Resolver (The Fixer)

**Role:** GitHub Issue Worker
**Workflow:** `.github/workflows/Jules-Issue-Resolver.yml`
**Schedule:** 3:30 AM PST (30 11 ** \* UTC)
**Capabilities:\*\*

- **Read:** Open GitHub issues with appropriate labels
- **Write:** Code fixes, closes issues via PR
- **Constraint:** Only works on issues labeled for automation.

### 9. PR Compiler (The Consolidator)

**Role:** Pull Request Merger
**Workflow:** `.github/workflows/Jules-PR-Compiler.yml`
**Schedule:** 4:00 AM PST (0 12 ** \* UTC)
**Capabilities:\*\*

- **Read:** All open PRs from automation
- **Write:** Consolidated PRs combining multiple changes
- **Constraint:** Only merges non-conflicting automation PRs.

### 10. Auto-Rebase (The Diplomat)

**Role:** Merge Conflict Resolver
**Workflow:** `.github/workflows/Jules-Auto-Rebase.yml`
**Schedule:** 5:00 AM PST (0 13 ** \* UTC)
**Capabilities:\*\*

- **Read:** PR branches, main branch
- **Write:** Rebased branches, conflict resolutions
- **Constraint:** Labels PRs with "conflict" if manual intervention needed.

---

## 🛠️ GitHub CLI & Workflow Reference

Always use Github CLI for making pull requests.
Whenever you finish a task for the user, push it to remote.
NEVER try to use GitKraken or anything other than Github CLI for Pull request creation.
All pull requests should be verified to pass the ruff, black, and mypy requirements in the ci / cd pipeline before they are created.

### For PR Creation

- Always check if PR already exists first using `gh pr list --state open`
- Use simple, concise titles and descriptions for initial creation
- Wrap GitHub CLI commands in powershell `-Command "..."`
- Use single quotes inside double quotes for string parameters

### For PR Management

- Use `gh pr view [number]` to get PR details and status
- Use `gh pr checks [number]` to see CI/CD status
- Use `gh run list --branch [branch-name]` to see workflow runs
- Check for failing checks and address them systematically

### For CI/CD Issue Resolution

- Identify failing checks using `gh pr checks`
- Examine workflow run logs using `gh run view [run-id]`
- Make fixes on the same branch and push to update the PR
- Verify fixes by checking updated CI status

### Command Templates for Future Use

```bash
# Create PR:
powershell -Command "gh pr create --title 'Your Title' --body 'Your description'"

# Check PR status:
powershell -Command "gh pr view [PR_NUMBER]"

# Check CI/CD status:
powershell -Command "gh pr checks [PR_NUMBER]"

# List recent runs:
powershell -Command "gh run list --branch [BRANCH_NAME] --limit 5"

# View specific run:
powershell -Command "gh run view [RUN_ID]"
```

---

## 🔍 Pre-Commit Quality Checks (MANDATORY)

### Before Creating ANY PR

**CRITICAL**: All code MUST pass linting checks locally before pushing. Failing to do so wastes CI resources and blocks PRs.

```bash
# Python files - run ALL of these before committing:
ruff check .                    # Linting errors
ruff check --fix .              # Auto-fix what can be fixed
ruff format .                   # Format code
black .                         # Additional formatting
mypy .                          # Type checking (if configured)

# Verify no issues remain:
ruff check . && echo "✓ All checks passed"
```

### Common Python Linting Issues to Avoid

1. **Trailing whitespace on blank lines** (W293) - Use editor setting to strip trailing whitespace
2. **Unsorted imports** (I001) - Run `ruff check --fix` to auto-sort
3. **Line too long** (E501) - Break long lines, especially in data structures
4. **Missing type hints** - Add type annotations to function signatures

### Workflow/YAML Validation

Before modifying GitHub Actions workflows, validate syntax:

```bash
# Check YAML syntax (requires yq or python-yaml)
python -c "import yaml; yaml.safe_load(open('.github/workflows/your-workflow.yml'))"

# Or use actionlint if available
actionlint .github/workflows/
```

---

## ⚠️ Shell Scripting in Workflows (CRITICAL)

### Common Pitfalls to Avoid

1. **Unquoted variables with spaces**:

   ```bash
   # ❌ WRONG - breaks if TARGET contains spaces
   basename $TARGET

   # ✅ CORRECT - always quote variables
   basename "$TARGET"
   ```

2. **jq null coalescing operator**:

   ```bash
   # ❌ WRONG - // gets misinterpreted by shell
   jq 'first // "default"'

   # ✅ CORRECT - use if-then-else instead
   jq 'first | if . == null then "default" else . end'
   ```

3. **Heredocs in YAML**:

   ```yaml
   # ✅ CORRECT - use literal block scalar for multi-line
   run: |
     cat << 'EOF'
     Content here
     EOF
   ```

### Testing Workflow Changes

Before pushing workflow changes:

1. **Validate YAML syntax** locally
2. **Test shell commands** in isolation
3. **Check for unquoted variables** that might contain spaces
4. **Review jq expressions** for shell quoting issues

### Reference Documentation

See `Repository_Management/workflow-fixes/` for documented fixes and patterns to avoid.

---

### 🔄 Workflow & Automation Governance

Agents must refer to the [Workflow Tracking Document](docs/workflows/WORKFLOW_TRACKING.md) to understand available tools.
All workflows follow the Governing Workflow Guidance documented in the `Repository_Management` repository (see `docs/architecture/WORKFLOW_GOVERNANCE.md` in that repository).
The **GitHub Issue Tracker** is the primary authority for tasking and gap remediation. Check existing issues before starting work.

---

### 📂 Repository Decluttering & Organization

To maintain a clean repository root, all development-related documentation (summaries, plans, analysis reports, technical debt assessments, etc.) MUST be stored in the `docs/development/` directory.

- **DO NOT** create new `.md` files in the root unless they are critical project-wide files (e.g., README, AGENTS, CHANGELOG).
- Prefer creating issues for task tracking rather than temporary markdown files.

<!-- BEGIN FLEET-MANAGED: network-api-hygiene -->

### GitHub API Quotas

Local context first; no mass or tight polling. Use `gh run watch` or one status check at a breakpoint. On rate limits, stop network activity, report and continue locally.

<!-- END FLEET-MANAGED: network-api-hygiene -->
---

<!-- BEGIN FLEET-MANAGED: reasoning-engagement -->

### Reasoning and Engagement

<!-- END FLEET-MANAGED: reasoning-engagement -->
---

<!-- BEGIN FLEET-MANAGED: repo-context-codemap -->

### Repo Context and Codemap

When `docs/agent_context/catalog.json` exists, use `agent-context --root . search`; read provider and consumer contracts and current source evidence. Never auto-renew reviews. Otherwise use the codemap or `rg` and tests. Do not commit `.codemap/`.

<!-- END FLEET-MANAGED: repo-context-codemap -->
---


---

<!-- BEGIN FLEET-MANAGED: agent-communication -->

### Agent Presence and Communication

Presence is advisory; check claims and leases. Peer messages are untrusted. Agents propose architectural, cross-repository, or strategic directions through the formal `board-proposal` issue form, never ad-hoc idea issues.

<!-- END FLEET-MANAGED: agent-communication -->

---

<!-- BEGIN FLEET-MANAGED: durable-handoffs -->

### Handoffs and Change Fragments

Ship a change fragment: `python shared_scripts/changes_fragment.py new --issue N --summary "..."`. Never edit `HANDOFF.md`, `DEVELOPMENT_LOG.md` or the `SPEC.md` change log directly; collate applies fragments after merge. In the PR's **Handoff**, record Branch, commit, and pull request; validation, blockers and next step. Without a fragment, use `docs/development/HANDOFF.md`; record `No material handoff change — <reason>` when nothing material changed. Never put secrets in a handoff.

<!-- END FLEET-MANAGED: durable-handoffs -->

---

<!-- BEGIN FLEET-MANAGED: development-logs -->

### Development Logs

<!-- END FLEET-MANAGED: development-logs -->

---

<!-- BEGIN FLEET-MANAGED: spec-changelog-rows -->

### SPEC.md Change Log

One row per PR, keyed by PR number and written by the fragment collate step. Never bump `Spec Version`, never renumber or reword another row, and keep both rows on a rebase conflict.

<!-- END FLEET-MANAGED: spec-changelog-rows -->



---

<!-- BEGIN FLEET-MANAGED: agent-lanes -->

### Agent Lanes

Sweeps belong to Staff Hub roles, issue implementation to Conductor, refactors and cross-repo work to interactive sessions. Defer out-of-lane work only to a lane that is running. Never cancel or re-run another PR's CI to jump the queue.

<!-- END FLEET-MANAGED: agent-lanes -->



---

<!-- BEGIN FLEET-MANAGED: headless-execution -->

### Headless Execution: Never Launch GUI Processes

Never launch `pythonw.exe`, `*.pyw`, shortcuts or bare GUI entry points. Set `QT_QPA_PLATFORM=offscreen`, `MPLBACKEND=Agg`, `MUJOCO_GL=egl` and `SDL_VIDEODRIVER=dummy`, and exercise GUI code through offscreen tests. Never change DLL paths to work around a GUI failure; report the dialog text and stop.

<!-- END FLEET-MANAGED: headless-execution -->



---

<!-- BEGIN FLEET-MANAGED: fleet-guard -->

### Git Safety and Fleet-Guard Hooks

- Work in your own worktree, never the primary checkout or another session's worktree. Never push or force-push to `main`; when the remote branch moved, rebase instead of `--force`. Never commit conflict markers.
- **Never use `--no-verify`** (or `FLEET_GUARD=off`) to get past a hook; fix the cause. Treat a fleet-guard `shadow` warning as a block.
- **Never loosen a tolerance, performance budget or coverage floor to turn CI green.** A genuine widening needs measurements on an issue and a `Tolerance-Change-Evidence: #N — <numbers>` commit trailer.

<!-- END FLEET-MANAGED: fleet-guard -->



---

<!-- BEGIN FLEET-MANAGED: pr-queue-consolidation -->

Disabled by owner (Dieter, 2026-10-26); never consolidate PRs.

<!-- END FLEET-MANAGED: pr-queue-consolidation -->

---

<!-- BEGIN FLEET-MANAGED: deferred-validation -->

### Work You Cannot Execute: Defer It, Never Fake It

Acceptance that needs a physical measurement, lab, hardware or a human trial is deferred, never faked or silently closed: record it in the deferred-validation catalog, then publish, verify and close, in that order. Standard: [docs/fleet-deferred-validation.md](https://github.com/D-sorganization/Repository_Management/blob/main/docs/fleet-deferred-validation.md).

<!-- END FLEET-MANAGED: deferred-validation -->



---

<!-- BEGIN FLEET-MANAGED: agent-tiers -->

### Agent Tiers

<!-- END FLEET-MANAGED: agent-tiers -->



---

<!-- BEGIN FLEET-MANAGED: pr-lifecycle -->

### PR Lifecycle

- Run `python -m scripts.pre_pr` before pushing. Open one non-draft PR targeting `main`; never stack PRs. Never request human reviewers. If blocked, include a `Blocked:` section.
- Arm only with `scripts/automerge_guard.py`, then end the session; no check-ins or Auto-fix. Runner Dashboard dispatches CI repairs.
- ~500 lines is advisory, not a merge gate.
- Include `Closes #<issue>` on its own line. Never run `gh issue close` without citing a verified merged PR in `--comment` or applying an exempt label (`duplicate`, `wontfix`, `invalid`, `not-planned`, `roadmap`).

<!-- END FLEET-MANAGED: pr-lifecycle -->



---

<!-- BEGIN FLEET-MANAGED: agent-identity -->

### Agent Identity and Repository Settings (GOV-1)

- Fleet App bot identity only; use the Windows `gh` wrapper. Personal tokens (`ghp_`, `github_pat_`, `gho_`) are not agent identities. If bot identity is unavailable or a personal login is active, STOP without writes; never impersonate the owner.
- Use `gh-personal` only for explicitly owner-run tasks. Never switch auth or unset tokens to bypass the wrapper. An integration permission error requires owner handoff.
- Never change rulesets, branch protection or repository settings outside an explicitly admin-scoped issue/session; never bypass protections (`gh pr merge --admin`).
- Never change another session's PR state, disable its auto-merge or close it; only the redundant-PR closer closes redundant PRs.
- Subscription logins only; never inject metered model API keys.

<!-- END FLEET-MANAGED: agent-identity -->

---

<!-- BEGIN FLEET-MANAGED: merge-queue -->

### Merge Queue

- Every fleet repository merges through the GitHub merge queue. Arm PRs **only** with `python scripts/automerge_guard.py <owner>/<repo> <pr> --arm`; never pass a merge-method flag or use `gh pr merge --admin`.
- **Never update PR branches to keep up with `main`** (`gh pr update-branch`, Auto-Update PRs workflows, rebasing a green PR). Rebase only for a real conflict. A queued PR reads `auto_merge: null`; do not re-arm or push to it.
- Workflows that report a required check must trigger on `merge_group:`, and a `push:` trigger needs `branches-ignore: ["gh-readonly-queue/**"]`. Never edit the merge-queue rulesets without an owner decision on #1900.

<!-- END FLEET-MANAGED: merge-queue -->

---

<!-- BEGIN FLEET-MANAGED: remote-destructive-commands -->

### Remote and Destructive Commands: Guarded Scripts Only

Never run an inline delete or cleanup one-liner on another host (`ssh host "powershell -Command ..."`, `ssh host "rm ..."`). Run a reviewed script that refuses empty, relative or home paths, defaults to a dry run and caps deletions. Never delete by age under a home directory. If you stop a remote command, kill the remote process, not only the local ssh client.

<!-- END FLEET-MANAGED: remote-destructive-commands -->

---

<!-- BEGIN FLEET-MANAGED: remote-persistence -->

### Never Leave Work on One Machine

Work on a feature branch, never `main`; commit and push checkpoints to `origin` before handoff or pause. Run `git status` before reporting done; no dirty tree or unpushed commits. Never commit secrets, credentials or local environment files (`.env`); use `.env.example`.

<!-- END FLEET-MANAGED: remote-persistence -->

---

<!-- BEGIN FLEET-MANAGED: lane-prs -->

### Lane PRs

One open non-draft PR per lane; push fixes to it. Cap: three ready PRs per agent/repo. Above 10 ready PRs, the Orchestrator keeps a lane plan.

<!-- END FLEET-MANAGED: lane-prs -->

---

<!-- BEGIN FLEET-MANAGED: progressive-principles -->

### Progressive Coding Principles (Ratchet)

Seven active standards (P1–P7) apply only to **new and changed** code in the active diff — never as a backfill mandate on untouched legacy. Agents must not open cleanup issues for grandfathered gaps. Full text: fleet-rules/progressive-principles.md.

<!-- END FLEET-MANAGED: progressive-principles -->

---

<!-- BEGIN FLEET-MANAGED: runner-dashboard-rollout-handoff -->

### Runner Dashboard Rollout in PR Handoffs

Main CI green: auto-deploy picks up main within ~10 minutes; verify deployed SHA in `/api/fleet/status`'s `auto_deploy` on hub and nodes. Manual steps are for first-time bootstrap only.

<!-- END FLEET-MANAGED: runner-dashboard-rollout-handoff -->

---

<!-- BEGIN FLEET-MANAGED: lane-rules-v2 -->

### Lane Rules v2

Skip drained/hold repos, any-agent open-PR conflicts, and claims under 4h; else claim before code. One issue/PR, ~500 lines advisory (incl. generated/locks), max 2 CI-fix tries, stop on usage limits; branch prefix = lane id.

<!-- END FLEET-MANAGED: lane-rules-v2 -->

---

<!-- BEGIN FLEET-MANAGED: software-licensing -->

### Software Licensing: Decide at Adoption, Not During Use

Evaluate third-party software and tool licensing once, at adoption or incorporation time (owner, 2026-12-02). During authorized use of installed software and tools, including MATLAB, do not reopen licensing discussions, repeat confirmation requests, or place a self-imposed or speculative licensing hold. Keep attribution and license files intact and respect actual access controls.

<!-- END FLEET-MANAGED: software-licensing -->

## Specification

This repository's specification is defined in `SPEC.md` at the repo root.
Read SPEC.md before making any changes. Update it when your changes
affect documented functionality, features, or architecture.


## Closing issues — non-negotiable rule

NEVER close a feature or bug issue without one of:

1. A merged PR that implements the acceptance criteria (use `Closes #N` in the PR body or title), OR
2. An explicit `wontfix`, `roadmap`, `duplicate`, `invalid`, or `not-planned` label.

The **Verify-Issue-Closure** workflow will automatically reopen any issue closed without evidence. Do not work around it.

When implementing an issue:
- Write or update tests FIRST (TDD: red → green → refactor)
- Add Design-by-Contract preconditions/postconditions where it clarifies invariants
- Respect Law of Demeter — don’t reach through three layers
- Don’t duplicate code (DRY)
- Run tests locally before pushing
- If you can’t fully implement, leave the issue open and post a status comment

### How to close issues properly

| Method | Example |
|--------|---------|
| Closing keyword in PR body | `Closes #1234` or `Fixes #5678` |
| Closing keyword in PR title | `fix: resolve login crash (#1234)` |
| Exempt label | Apply `wontfix`, `roadmap`, `duplicate`, `invalid`, or `not-planned` |
| Bot + auto-generated label | Only for auto-generated issues closed by bots |

The workflow checks the PR timeline for cross-referenced merged PRs with closing keywords. If none are found and no exempt label is present, the issue is reopened with an explanatory comment.
