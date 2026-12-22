# Learning CI with this repo

## 1. What CI is

**Continuous Integration** means every change pushed to the repository is automatically
checked (built, linted, tested) on a clean machine. If a check fails, the change is
marked red and should not be merged. This catches problems minutes after they are
written instead of days later in production.

## 2. The building blocks of GitHub Actions

| Term | Meaning | In this repo |
|---|---|---|
| **Workflow** | A YAML file in `.github/workflows/`. One repo can have many. | `ci.yml` |
| **Trigger** (`on:`) | The event that starts the workflow. | push to `main`, pull request, manual button |
| **Job** | A group of steps that runs on one fresh virtual machine (a **runner**). Jobs run in parallel unless linked with `needs`. | `lint`, `test` |
| **Step** | One command (`run:`) or one reusable **action** (`uses:`). Steps in a job run in order and share files. | `pip install`, `pytest` |
| **Action** | A reusable step someone published, e.g. `actions/checkout@v4`. | checkout, setup-python, upload-artifact |
| **Runner** | The machine that runs a job. `ubuntu-latest` is a free GitHub-hosted Linux VM, wiped after every job. | `ubuntu-latest` |

## 3. Walking through `ci.yml`

1. **`on:`** The workflow runs on every push to `main`, on every pull request into `main`,
   and when you click **Run workflow** in the Actions tab (`workflow_dispatch`).
2. **`concurrency:`** If you push twice quickly, the older run is cancelled. This saves minutes.
3. **`permissions: contents: read`** The automatic `GITHUB_TOKEN` can only read code. Always give
   the minimum access a workflow needs.
4. **`lint` job** Cheap checks run first. Ruff checks code style and common bugs, and that
   formatting is consistent.
5. **`test` job**
   - `needs: lint` waits for lint to pass. No point running tests on code that fails lint.
   - `strategy.matrix` creates **three copies** of the job, one per Python version, running in parallel.
   - `fail-fast: false` lets all three finish, so you see every failing version.
   - `--cov-fail-under=80` fails the build if tests cover less than 80% of the code.
6. **`cache: pip`** Downloaded packages are saved and reused next run, so installs are faster.
   The cache key changes when `requirements-dev.txt` changes.
7. **`upload-artifact`** Saves `coverage.xml` from the run. Download it from the run's summary page.

Each job starts on a **brand-new machine**. That is why every job repeats
`checkout`, `setup-python` and `pip install`: nothing carries over between jobs unless you
pass it with artifacts or caches.

## 4. Exercises (do them in order)

Push each change on a **new branch** and open a **pull request**, so you see how CI protects `main`.

1. **Green run.** Push the repo as-is. Open the **Actions** tab and watch `lint` then the three `test` jobs.
2. **Break a test.** In `app/main.py`, change `return a + b` to `return a - b`. Open a PR.
   The tests go red. Open the failed step and read the error, then revert.
3. **Break the lint.** Add an unused `import os` to `app/main.py`. Only `lint` fails, and
   `test` is **skipped** because of `needs: lint`.
4. **Drop coverage.** Add a new function to `app/main.py` without a test. Watch whether
   coverage stays above 80%. Then write a test for it.
5. **Protect `main`.** In **Settings → Branches → Add rule** for `main`, tick
   *Require status checks to pass* and select `lint` and the `test` jobs. Now a red PR
   cannot be merged. This is how teams enforce CI.
6. **Add a Python version.** Add `"3.13"` to the matrix and see a fourth job appear.
7. **Run it manually.** Actions tab → CI → **Run workflow**.
8. **Download the artifact.** Open a finished run and download `coverage-report`.

## 5. Interview questions you can now answer

- What is the difference between a workflow, a job and a step?
- Why do jobs repeat checkout and install steps?
- How do you make one job wait for another? (`needs`)
- How do you test against several versions at once? (`matrix`)
- How do you speed up a pipeline? (caching, cancelling stale runs, fast checks first)
- How do you stop broken code from reaching `main`? (required status checks)
