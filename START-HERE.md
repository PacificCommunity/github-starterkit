# Using github-starterkit

This repository is a starting point for a new application repository. The files are placed at the repository root so you can clone it, fill in the details, and add application code.

## Steps

1. Choose a name for your new repository. Use lowercase, hyphen-separated, product-oriented naming (for example, `fisheries-portal-api`).
2. Clone only the latest commit with the GitHub CLI. Replace `your-repository-name` with the name you chose.

   ```bash
   gh repo clone ainsofs-spc/github-starterkit your-repository-name -- --depth 1
   ```

   Delete the cloned `.git` directory to remove the starter kit commit and remote.

3. Update `README.md` with the application's purpose and relevant instructions.
4. Update `spc-meta.yml` with the repository name, type, technical owner, applicable product owner and delivery team, lifecycle state and related repositories.
5. For a public repository, complete `CONTRIBUTING.md` and `SECURITY.md`, including a real private security reporting channel. For a private repository, keep or remove these two files as appropriate.
6. Add your application files and any technology-specific files such as `.gitignore`, tests and deployment configuration.
7. Delete this `START-HERE.md` file.
8. Create the new repository in the approved GitHub organisation, initialise Git locally, commit and push your application to the new repository.

## Minimum governance requirements

- All repositories: `README.md` and `spc-meta.yml`.
- Public repositories: also `CONTRIBUTING.md` and `SECURITY.md`.
- At least one Technical Owner is required.
- Product Owner and Delivery Team are required for active and maintenance repositories.
- Lifecycle state: `prototype`, `active`, `maintenance` or `archived`.
- Repository type: `product`, `shared` or `platform`.

## Optional additions

Use a suitable `.gitignore` for your application language. Depending on the project, consider `LICENSE` (after approval of licensing terms), `CODE_OF_CONDUCT.md`, `CHANGELOG.md`, and GitHub issue/pull request templates. These are not additional mandatory files under the referenced governance model.

Source: Architecture - GitHub Organisation Model for SPC v0.4 (22 September 2026), sections 5-7 and appendices. Templates are adapted for direct cloning and use.
