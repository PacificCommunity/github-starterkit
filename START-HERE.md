# Set up an SPC application repository

You need Git and a GitHub account with permission to create repositories in
`PacificCommunity`. Ask an organisation administrator if you need help.
Choose a lowercase, hyphen-separated repository name and confirm the approved
visibility for your project. The commands below use `my-project` as an example.

## 1. Clone the starter kit

If **Use this template** is available on GitHub, you can follow the
[GitHub template steps](#use-the-github-template-button) to create the
repository there first.

Open a terminal (Git Bash on Windows). Replace `my-project` with your project
name. Run this command once. If you already cloned from the README, open the
folder you created.

```bash
git clone https://github.com/PacificCommunity/github-starterkit.git my-project
```

In your file manager, open the **new project folder** and turn on hidden items.
Delete the hidden `.git` folder in that copy. It contains the starter kit's
history and its connection to GitHub. Keep `.github`, which contains the
automated checks.

## 2. Make the files your own

In the terminal, open the project folder and copy the project README over
the starter kit's README.

```bash
cd my-project
cp templates/README.md README.md
```

- **`README.md`**. Replace the example title and instructions. Explain what
  the project does, who it serves and how to run it.
- **`spc-meta.yml`**. Fill in the fields below. Keep the YAML indentation when
  editing. The [optional setup helper](#optional-python-commands) can fill in
  the README title and description and prompt you for the metadata.
- **Application files**. Add your code, tests and configuration.
- **`CONTRIBUTING.md` and `SECURITY.md`**. Keep and adapt both for a public
  repository. The starter security policy uses GitHub private vulnerability
  reporting. If the project uses another approved private channel, update
  `SECURITY.md`. Replace the starter kit's setup and test instructions in
  `CONTRIBUTING.md` with the instructions for your project. For a private or
  internal repository, these files are optional.
  If you delete `CONTRIBUTING.md`, remove the Contributing section from your README.

| Metadata field | What to enter |
| --- | --- |
| `repository.name` | The exact name you will use on GitHub |
| `repository.type` | `product`, `shared` or `platform` |
| `lifecycle.state` | `prototype`, `active`, `maintenance` or `archived` |
| `ownership.technical_owners` | At least one Technical Owner role. Person names are optional |
| `ownership.product_owner` and `ownership.delivery_team` | A Product Owner role and Delivery Team for `active` and `maintenance` projects |
| `links.related_repositories` | Related repositories, or `[]` if there are none |

## 3. Clean up the starter files

Keep this guide open until you finish. Delete these files from the new project
after you have copied the README and finished any optional setup commands.

- `START-HERE.md`
- `templates/README.md`
- `scripts/setup_project.py`
- `.github/workflows/repository-standards-tests.yml`
- `tests/test_validate_repository.py`
- `tests/repository_standards_cases.yml`

Review `AGENTS.md` and adapt or remove the starter kit's Git conventions for
your project. Check the links in your customised `CONTRIBUTING.md` before
publishing.

Keep your customised `README.md` and `spc-meta.yml`. Keep
`.github/workflows/repository-standards.yml` and `scripts/validate_repository.py`
together so GitHub can run the standards check.

If your project uses a different licence, put it in `LICENSE` and keep the original MIT licence in `LICENSES/MIT.txt` for any retained starter kit material.

## 4. Publish and check the project

- **If you cloned the starter kit directly**, create an empty repository on GitHub
   under **PacificCommunity**. Use the same name as in `spc-meta.yml` and choose
   the approved visibility. Leave the options to add a README, `.gitignore`
   and licence unchecked. Follow GitHub's guide to set up Git in your project
   folder, make your first commit and upload it.
   [Add local code to GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)
- **If you used GitHub's template button**, your GitHub repository already exists.
   Commit your changes and push them there.

After publishing, open the project's **Actions** tab and check **Repository
standards**. If the check fails, open the run to see what needs fixing.

If your public project uses the starter security policy, enable **Private
vulnerability reporting** in the project's settings. Verify that visitors can
find **Report a vulnerability** on the repository's **Advisories** page.
[Configure private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)

## Use the GitHub template button

These steps apply when template mode is enabled on the starter kit. If the
button is unavailable, follow [step 1](#1-clone-the-starter-kit).

On the starter kit's GitHub page, select **Use this template → Create a new
repository**. Choose **PacificCommunity** as the owner, enter the repository
name and select the approved visibility. Open the new repository, select
**Code** and copy its HTTPS URL. In your terminal, run `git clone` followed by
that URL.

Keep the new project's `.git` folder and continue with
[step 2](#2-make-the-files-your-own).

## Optional Python commands

Use Python 3.9 or newer. After copying the README in step 2, run these commands
in the project folder. On Windows, use `python` to create the environment and
`.venv/Scripts/python.exe` wherever the examples use `.venv/bin/python`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install ruamel.yaml
.venv/bin/python scripts/setup_project.py
```

Press Enter at a prompt to keep its current value or skip the action. Review
`README.md` and `spc-meta.yml` afterward and fill in any remaining placeholders.

To run the standards check locally, finish the cleanup in step 3 first. Replace
`my-project` and `private` with your repository name and actual visibility
(`public`, `private` or `internal`).

```bash
.venv/bin/python scripts/validate_repository.py \
  --owner PacificCommunity --name my-project --visibility private
```
