# Set up an SPC application repository

Create your repository using **Use this template → Create a new repository**
on the [SPC GitHub Starter Kit](https://github.com/PacificCommunity/github-starterkit).
Choose **PacificCommunity** as the owner and use the visibility approved for
your project. Leave **Include all branches** unchecked to use the default branch.

## Configure your project

1. Clone the new repository, create a setup branch and copy the README scaffold
   to the root. Replace `fisheries-portal-api` with your repository name and
   `123` with your setup ticket number.

   ```bash
   git clone https://github.com/PacificCommunity/fisheries-portal-api.git
   cd fisheries-portal-api
   git switch --no-track -c chore/123-initial-setup
   cp templates/README.md README.md
   ```

2. Update `README.md` with the project name, purpose, setup and development
   instructions. Fill in `spc-meta.yml` with the exact GitHub repository name,
   repository type, owners, delivery team, lifecycle state and related
   repositories as applicable. You can use the [setup helper](#optional-setup-helper)
   for the README title and description and the metadata fields.
3. Add the application files, tests and any project-specific configuration such
   as `.gitignore` entries or deployment settings.
4. For a public repository, keep `CONTRIBUTING.md` and `SECURITY.md` and adapt them
   to your project. Enable [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)
   or document another approved private reporting channel in `SECURITY.md`.
   For a private or internal repository, keep or remove those files as
   appropriate. If you remove `CONTRIBUTING.md`, also remove its README section.
5. Remove the starter kit files listed below. Commit the setup changes and open
   a pull request. The standards check may flag placeholders until you finish
   the setup.

## Remove starter kit files

- `START-HERE.md`
- `templates/README.md`
- `scripts/setup_project.py`
- `.github/workflows/repository-standards-tests.yml`
- `tests/test_validate_repository.py` and `tests/repository_standards_cases.yml`

Keep `README.md` and `spc-meta.yml`, along with
`.github/workflows/repository-standards.yml` and `scripts/validate_repository.py`.
The workflow and validator work together to check your repository on pull
requests and pushes to the default branch.

## SPC repository standards

- Use a lowercase, hyphen-separated, product-oriented repository name.
- Keep `README.md` and `spc-meta.yml` in every repository. Public repositories
  also need `CONTRIBUTING.md` and `SECURITY.md`.
- Record at least one Technical Owner role. Active and maintenance repositories
  also need a Product Owner role and a Delivery Team.
- Choose one repository type (`product`, `shared` or `platform`) and one
  lifecycle state (`prototype`, `active`, `maintenance` or `archived`).

The validator checks repository naming, required files and metadata. In review,
check that the README explains how to use the application and that the private
reporting channel documented by a public repository works.

## Optional setup helper

After copying the README scaffold, run the helper from the repository root with
Python 3.9 or newer. On Windows, use the equivalent Python commands for your shell.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install ruamel.yaml
.venv/bin/python scripts/setup_project.py
```

Press Enter to keep a current value or skip an action. You can rerun the helper
until setup is complete.

You can also use the same environment to run the repository standards check
locally. Substitute your GitHub repository name and its actual visibility.

```bash
.venv/bin/python scripts/validate_repository.py \
  --owner PacificCommunity --name fisheries-portal-api --visibility private
```
