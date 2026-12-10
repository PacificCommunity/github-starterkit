# SPC GitHub Starter Kit

<!-- spc-starter-kit-readme -->

Use this starter kit to create a code repository in the Pacific Community (SPC)
GitHub organisation. It provides ownership and lifecycle metadata, public
contribution and security policies, and an automated repository standards check.

## Getting started

1. Clone or download a copy of this repository (remove the .git folder if cloned)
2. Update the [README.md](README.md) and [spc-meta.yml](spc-meta.yml) files
3. For public repositories also update [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [LICENSE.md](LICENSE.md) files.
4. Update or remove [AGENTS.md](AGENTS.md) file.
5. [Clean up unneeded files](#post-setup-cleanup).

## README template

Update the [README.md](README.md) or copy a template one from
[templates/README.md](templates/README.md)

## Ownership and lifecycle metadata template

Update the [spc-meta.yml](spc-meta.yml) for your project or copy a
template from [templates/spc-meta.yml](templates/spc-meta.yml)

## For private repositories

Optionally delete [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md)

## For public repositories

Keep and adapt [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

If you keep the starter security policy, enable **Private vulnerability reporting** in GitHub settings and verify that **Report a vulnerability** is available on the **Advisories**
page.

## LICENSING

If your project uses a different licence, put it in `LICENSE` and keep
the original [MIT licence](LICENSE) in `LICENSES/MIT.txt` for retained
starter kit material.

## Post setup cleanup

You can safely remove these files once you have completed the [Getting started](#getting-started) guide.

- `templates/`
- `tests/`

## Tests

Use Python 3.12, as in CI. From your repository folder, create a virtual
environment next to the checkout. On Windows, use `python` to create the
environment and `../spc-standards-venv/Scripts/python.exe` in place of
`../spc-standards-venv/bin/python`.

```bash
python3 -m venv ../spc-standards-venv
../spc-standards-venv/bin/python -m pip install ruamel.yaml
../spc-standards-venv/bin/python -B scripts/validate_repository.py \
  --owner PacificCommunity --name github-starterkit --visibility public
```

## Contributing

Follow [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md).
Use [SECURITY.md](SECURITY.md) to report vulnerabilities privately.
