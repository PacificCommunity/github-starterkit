# Set up an SPC application repository

## Clone the starter kit

If you completed the clone command in the README, use the folder you already
created. Otherwise, open a terminal (Git Bash on Windows) and run this command.
Replace `my-project` with a lowercase, hyphen-separated name for your
project.

```bash
git clone https://github.com/PacificCommunity/github-starterkit.git my-project
```

Once the clone finishes, open the newly created folder in your file manager.
Show hidden items and delete the `.git` folder inside it. That folder holds the
starter kit's Git history and its connection to the starter kit on GitHub.
Keep the `.github` folder, which contains the automated checks.

## Optional: create the repository on GitHub first

On the [SPC GitHub Starter Kit](https://github.com/PacificCommunity/github-starterkit),
select **Use this template → Create a new repository**. Choose
**PacificCommunity** as the owner and select the visibility approved for the
project. In the new repository, select **Code** and copy the HTTPS URL. Run
`git clone` followed by the copied URL. Keep the new repository's `.git` folder
and continue with the steps below.

## Configure your project

1. In your terminal, open the new project folder and copy the project README
   scaffold over the root `README.md`. Use your folder name in the `cd` command.

   ```bash
   cd my-project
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
   to your project. The starter security policy uses GitHub private reporting.
   If your project uses another approved private reporting channel, document
   it in `SECURITY.md`. For a private or internal repository, keep or remove
   those files as appropriate. If you remove `CONTRIBUTING.md`, also remove its
   README section.
5. Remove the starter kit files listed below, then publish your project.

## Remove starter kit files

- `START-HERE.md`
- `templates/README.md`
- `scripts/setup_project.py`
- `.github/workflows/repository-standards-tests.yml`
- `tests/test_validate_repository.py` and `tests/repository_standards_cases.yml`

Keep `README.md` and `spc-meta.yml`, along with
`.github/workflows/repository-standards.yml` and `scripts/validate_repository.py`.
The workflow runs the validator in GitHub Actions after you publish the project.

Keep the starter kit's MIT copyright and permission notices with any copies or
substantial portions of the starter kit you retain. Use the licensing terms
approved for the code you add to the project.

## Publish the project to GitHub

If you cloned the starter kit directly, create an empty repository in
`PacificCommunity` with the approved visibility. Leave GitHub's options to add
a README, `.gitignore` and licence unchecked. Then follow GitHub's guide to
initialise Git in your project folder, save your first commit and upload it to
the new repository. [Add local code to GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)

If you already created your project repository with **Use this template**,
commit and push your changes to that repository.

After uploading, open the project's **Actions** tab to see the repository
standards check. If the public project uses the starter security policy,
enable [GitHub private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)
in its settings.

If you cannot create a repository in `PacificCommunity`, ask an organisation
administrator for help.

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
  --owner PacificCommunity --name my-project --visibility private
```
