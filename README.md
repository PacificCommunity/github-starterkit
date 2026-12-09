# SPC GitHub Starter Kit

<!-- spc-starter-kit-readme -->

Use this template to create an application repository in the Pacific Community
(SPC) GitHub organisation. It includes a project README scaffold, SPC ownership
and lifecycle metadata, contribution and security guidance, and an automated
repository standards check.

## Start by cloning the starter kit

Open a terminal and run the command below. Replace `my-project` with
your project's repository name. On Windows, use Git Bash.

```bash
git clone https://github.com/PacificCommunity/github-starterkit.git my-project
```

Open [START-HERE.md](START-HERE.md) in the folder you just created. It shows you
how to replace this README with `templates/README.md`, customise the project and
publish it to `PacificCommunity`.

If you prefer to start on GitHub, use **Use this template → Create a new
repository** and follow the [GitHub setup option](START-HERE.md#optional-create-the-repository-on-github-first).

## Maintain the starter kit

See [CONTRIBUTING.md](CONTRIBUTING.md) for pull request guidelines and
[SECURITY.md](SECURITY.md) for private vulnerability reporting.

Run the validator tests from the repository root with Python 3.12, the version
used in GitHub Actions.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install ruamel.yaml
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_repository.py \
  --owner PacificCommunity --name github-starterkit --visibility public
```

### Release checklist

1. Review the branches, tags, history, issues, pull requests and attachments
   that will be visible when the repository becomes public. Confirm SPC's
   approved licensing terms for reuse of the starter files.
2. Merge the reviewed starter kit changes into the default branch. In the
   repository's **Settings**, select **Template repository**. GitHub uses the
   default branch when staff create a repository with the default options.
   [GitHub template settings](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository)
3. Set the repository visibility to **Public** and enable **Private
   vulnerability reporting**. Verify that the **Security** tab offers **Report
   a vulnerability** to visitors. [Repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)
   · [Private vulnerability reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)
