# CI/CD pipeline and security gates

Workflow: `.github/workflows/tests.yml` (runs on every push / pull request).

| Job | Purpose | Fails the build when |
|---|---|---|
| `tests` | Django tests on in-memory SQLite + migration check | a test fails or a model has no migration |
| `postgres` | The same tests against PostgreSQL 17 | a test fails on PostgreSQL |
| `sast` | **Static** analysis with bandit on deployed code (`config`, `incidents`, `cv`) | medium/high finding |
| `dependencies` | `pip-audit` on `requirements.txt` (known CVEs) | a vulnerable pinned package |
| `secrets` | `detect-secrets` on tracked files | a potential secret is committed |
| `dast` | **Dynamic** scan: the app runs in CI, OWASP ZAP baseline attacks it | a FAIL-level ZAP alert |
| `release-gate` | Needs every job above | any job above failed |

The deliberately vulnerable `training/` lab is excluded from bandit because it is never deployed.

## What blocks a deployment (honest limits)

Vercel's Git integration deploys a pushed commit **without waiting** for GitHub Actions, and gating
deployments on checks is not available on the Hobby plan. Two ways to get a real gate:

1. **Pull-request flow (works on Hobby):** protect `main` in GitHub (Settings → Branches →
   "Require status checks": `release-gate`) so nothing reaches `main`, hence production, unless the
   pipeline is green. Develop on branches, merge by pull request.
2. **Deploy from Actions:** disable Vercel's Git auto-deploy and deploy with the Vercel CLI in a job
   that `needs: release-gate` (requires `VERCEL_TOKEN`, `VERCEL_ORG_ID`, `VERCEL_PROJECT_ID` as
   GitHub secrets). Not configured here.

## Roles (least privilege)

| Role | How it is defined | Can |
|---|---|---|
| Simple user | normal account (no permission) | create incidents, see only their own |
| Administrator | superuser (holds `incidents.delete_incident`) | see all incidents, delete with confirmation |

`is_staff` alone grants **no** delete right (tested). Deletion is POST + CSRF only, 403 for simple users.
