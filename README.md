# SPC GitHub Starter Kit

<!-- spc-starter-kit-readme -->

A starting point for SPC staff creating an application repository in
`PacificCommunity`. It includes a project README, SPC ownership and lifecycle
metadata, and a GitHub Actions check for repository standards.

## Get started

Open a terminal (Git Bash on Windows). In the command below, replace
`my-project` with your intended repository name.

```bash
git clone https://github.com/PacificCommunity/github-starterkit.git my-project
```

Follow [START-HERE.md](START-HERE.md) in the new folder to replace this README
with the project scaffold, fill in the SPC metadata, and publish to GitHub.
If **Use this template** is available on GitHub, you can also
[create your project from the template](START-HERE.md#use-the-github-template-button).

## Work on the starter kit

For changes to the starter kit itself, see [CONTRIBUTING.md](CONTRIBUTING.md).
Report vulnerabilities privately using [SECURITY.md](SECURITY.md).

Run the checks from the starter kit folder with Python 3.12, the version used
by GitHub Actions. On Windows, use `python` to create the environment and
`.venv/Scripts/python.exe` for the remaining commands.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install ruamel.yaml
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_repository.py \
  --owner PacificCommunity --name github-starterkit --visibility public
```

## License

The starter kit uses the [MIT License](LICENSE). Your project can use its own approved licence.
