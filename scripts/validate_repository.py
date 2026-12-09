"""Validate the repository standards documented in START-HERE.md."""

import argparse
import re
from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

APPROVED_OWNER = "pacificcommunity"
STARTER_NAME = "github-starterkit"
REPOSITORY_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
PLACEHOLDERS = {
    "<repository-name>",
    "<role name>",
    "<optional person name>",
    "<team | programme | project | division>",
}
SECURITY_PLACEHOLDER = "<approved security contact or private reporting channel>"


def populated(value):
    return isinstance(value, str) and bool(value.strip())


def owner_has_role(owner, allow_placeholders):
    if not isinstance(owner, dict):
        return False
    role = owner.get("role")
    return populated(role) and (allow_placeholders or role.strip() not in PLACEHOLDERS)


def validate_metadata(content, name, is_starter, errors):
    try:
        metadata = YAML(typ="safe").load(content)
    except YAMLError as error:
        errors.append(f"spc-meta.yml: invalid YAML ({error})")
        return

    if not isinstance(metadata, dict):
        errors.append("spc-meta.yml: expected a mapping at the root")
        return

    def section(key):
        value = metadata.get(key, {})
        if isinstance(value, dict):
            return value
        errors.append(f"spc-meta.yml: {key} must be a mapping")
        return {}

    repository = section("repository")
    metadata_name = repository.get("name")
    if metadata_name != name and not (is_starter and metadata_name == "<repository-name>"):
        errors.append(f"spc-meta.yml: repository.name must match the GitHub repository name ({name})")
    if repository.get("type") not in ("product", "shared", "platform"):
        errors.append("spc-meta.yml: repository.type must be product, shared, or platform")

    state = section("lifecycle").get("state")
    if state not in ("prototype", "active", "maintenance", "archived"):
        errors.append("spc-meta.yml: lifecycle.state must be prototype, active, maintenance, or archived")

    ownership = section("ownership")
    technical_owners = ownership.get("technical_owners")
    if not isinstance(technical_owners, list) or not any(
        owner_has_role(owner, is_starter) for owner in technical_owners
    ):
        errors.append("spc-meta.yml: ownership.technical_owners needs at least one populated role")

    if state in ("active", "maintenance"):
        if not owner_has_role(ownership.get("product_owner"), is_starter):
            errors.append("spc-meta.yml: ownership.product_owner.role is required for active and maintenance")
        team = ownership.get("delivery_team")
        if not populated(team) or (not is_starter and team.strip() in PLACEHOLDERS):
            errors.append("spc-meta.yml: ownership.delivery_team is required for active and maintenance")

    related = section("links").get("related_repositories", [])
    if not isinstance(related, list) or not all(populated(entry) for entry in related):
        errors.append("spc-meta.yml: links.related_repositories must be a list of non-empty strings")


def validate_repository(root, owner, name, visibility):
    errors = []
    normalized_owner = owner.casefold()
    is_starter = normalized_owner == APPROVED_OWNER and name == STARTER_NAME

    def required_file(filename):
        try:
            content = (root / filename).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            content = ""
        if not content.strip():
            errors.append(f"{filename}: add a readable, non-empty file at the repository root")
        return content

    if normalized_owner != APPROVED_OWNER:
        errors.append(f"GitHub organisation: the repository must belong to {APPROVED_OWNER}")
    if not REPOSITORY_NAME.fullmatch(name):
        errors.append("GitHub repository name: use lowercase letters, digits, and single separating hyphens")
    if visibility not in ("public", "private", "internal"):
        errors.append("GitHub repository visibility: expected public, private, or internal")

    readme = required_file("README.md")
    if not is_starter:
        if "<!-- spc-starter-kit-readme -->" in readme:
            errors.append("README.md: replace the starter kit README with the project README")
        elif re.search(r"^#\s+Project Name\s*$", readme, re.MULTILINE) or (
            "Short description of the repository, including:" in readme
        ):
            errors.append("README.md: replace the starter title and description")
        if (root / "START-HERE.md").exists():
            errors.append("START-HERE.md: remove the setup guide from the application repository")

    metadata = required_file("spc-meta.yml")
    if metadata.strip():
        validate_metadata(metadata, name, is_starter, errors)

    if visibility == "public" or is_starter:
        required_file("CONTRIBUTING.md")
        security = required_file("SECURITY.md")
        if security and not is_starter and SECURITY_PLACEHOLDER in security:
            errors.append("SECURITY.md: replace the starter contact with a private reporting channel")

    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--visibility", required=True)
    args = parser.parse_args()

    errors = validate_repository(Path.cwd(), args.owner, args.name, args.visibility)
    for error in errors:
        print(error)

    if errors:
        return 1
    print("Repository standards checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
