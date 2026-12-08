# Using github-starterkit

This repository is a starting point for a new application repository. The files are placed at the repository root so you can clone it, fill in the details, and add application code.

## Steps

Follow these steps to set up your new repository. You can use the [optional setup script](#optional-setup-script) to fill in the project title and description in `README.md` and the metadata in `spc-meta.yml`.

1. Choose a name for your new repository. Use lowercase, hyphen-separated, product-oriented naming (for example, `fisheries-portal-api`).
2. Clone only the latest commit with Git. Replace `fisheries-portal-api` with the name you chose in step 1.

   ```bash
   git clone --depth 1 https://github.com/PacificCommunity/github-starterkit.git fisheries-portal-api
   ```

   Delete the cloned `.git` directory to remove the starter kit commit and remote.

3. Update `README.md` with the application's purpose and relevant instructions.
4. Update `spc-meta.yml` with the repository name, type, technical owner, applicable product owner and delivery team, lifecycle state and related repositories.
5. For a public repository, complete `CONTRIBUTING.md` and `SECURITY.md`, including a real private security reporting channel. For a private repository, keep or remove these two files as appropriate.
6. Add your application files and any technology-specific files such as `.gitignore`, tests and deployment configuration.
7. Remove the [starter-only files](#remove-starter-only-files).
8. Create the new repository in the approved GitHub organisation, initialise Git locally, commit and push your application to the new repository.

## Remove starter-only files

- Delete `START-HERE.md` after completing setup. Remove the link to it at the top of `README.md` if it is still there.
- Delete `scripts/setup_project.py` when you finish using the optional setup helper. You can delete it immediately if you fill in the README and metadata by hand.
- Delete `.github/workflows/repository-standards-tests.yml`, `tests/test_validate_repository.py`, and `tests/repository_standards_cases.yml` from the new application repository. They test the starter kit's validator. Keep any application tests you add.
- For a private repository, you may delete `CONTRIBUTING.md` and `SECURITY.md`. Remove the contribution link from `README.md` if you delete `CONTRIBUTING.md`. Public repositories must keep and complete both files.

Keep `README.md` and `spc-meta.yml` in every repository. Keep `.github/workflows/repository-standards.yml` and `scripts/validate_repository.py` together to validate the new repository in GitHub Actions.

## Minimum governance requirements

- All repositories: `README.md` and `spc-meta.yml`.
- Public repositories: also `CONTRIBUTING.md` and `SECURITY.md`.
- At least one Technical Owner is required.
- Product Owner and Delivery Team are required for active and maintenance repositories.
- Lifecycle state: `prototype`, `active`, `maintenance` or `archived`.
- Repository type: `product`, `shared` or `platform`.

## Optional setup script

Run the setup helper with Python 3.9 or newer to update the project title and description in `README.md` and fill in `spc-meta.yml`.

```bash
python3 -m pip install ruamel.yaml
python3 scripts/setup_project.py
```

Press Enter at any prompt to keep the current value. Rerun the helper whenever you have more details.

## Optional additions

Use a suitable `.gitignore` for your application language. Depending on the project, consider `LICENSE` (after approval of licensing terms), `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, and GitHub issue/pull request templates. These are not additional mandatory files under the referenced governance model.

Source: Architecture - GitHub Organisation Model for SPC v0.4 (22 September 2026), sections 5-7 and appendices. Templates are adapted for direct cloning and use.

## Repository standards checks

The GitHub Actions workflow checks application repositories on pull requests and
pushes to the default branch. It checks repository naming, required files,
ownership and lifecycle metadata, and the starter security contact placeholder.

During review, confirm that the repository name is product-oriented, the README
explains the application and how to use it, and the application-specific files
are present. For public repositories, confirm that the contribution guidance
is complete and the documented private security reporting channel works.
