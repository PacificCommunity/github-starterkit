"""Interactively fill in the starter README and SPC repository metadata."""

import re
import stat
import sys
from io import StringIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from textwrap import indent

ROOT = Path(__file__).resolve().parent.parent
DESCRIPTION = re.compile(
    r"^<!-- project-description:start -->(\r?\n)(.*?)"
    r"(?=^<!-- project-description:end -->\r?$)",
    re.MULTILINE | re.DOTALL,
)


def prompt(label, current="", choices=()):
    """Return the current value when the user skips this prompt."""
    options = f" ({'/'.join(choices)})" if choices else ""
    default = f" [{current}]" if current else ""
    while True:
        answer = input(f"{label}{options}{default}: ").strip()
        if not answer:
            return current
        if not choices or answer in choices:
            return answer
        print(f"Enter one of: {', '.join(choices)}, or press Enter to skip.")


def update_readme(readme):
    description = DESCRIPTION.search(readme)
    title = re.search(r"^# (.+?)(?=\r?$)", readme, re.MULTILINE)
    if not description or not title or title.end() > description.start():
        raise ValueError("README.md needs a project heading and description markers.")

    current_title = title[1]
    new_title = prompt("README project title", current_title)
    print("Current README description:")
    print(indent(description[2].rstrip("\r\n"), "  "))
    new_description = prompt("New README description (one line)")
    if new_description:
        readme = (
            readme[:description.start(2)]
            + new_description + description[1]
            + readme[description.end(2):]
        )
    return readme[:title.start(1)] + new_title + readme[title.end(1):]


def update_owner(owner, label):
    owner["role"] = prompt(f"{label} role", owner["role"])
    owner["name"] = prompt(f"{label} name", owner["name"])


def update_technical_owners(owners):
    for index in range(len(owners) - 1, -1, -1):
        owner = owners[index]
        label = f"Technical owner {index + 1}"
        action = prompt(
            f"{label} [{owner['role']} / {owner['name']}]",
            choices=("edit", "remove"),
        )
        if action == "edit":
            update_owner(owner, label)
        elif action == "remove":
            del owners[index]

    while role := prompt("New technical owner role (Enter to continue)"):
        owners.append({"role": role, "name": prompt("New technical owner name")})


def update_related_repositories(repositories):
    for index in range(len(repositories) - 1, -1, -1):
        label = f"Related repository {index + 1}"
        action = prompt(f"{label} [{repositories[index]}]", choices=("edit", "remove"))
        if action == "edit":
            repositories[index] = prompt(label, repositories[index])
        elif action == "remove":
            del repositories[index]

    while repository := prompt("New related repository (Enter to continue)"):
        repositories.append(repository)


def update_metadata(metadata):
    repository = metadata["repository"]
    repository["name"] = prompt("SPC repository name", repository["name"])
    repository["type"] = prompt(
        "Repository type", repository["type"], ("product", "shared", "platform")
    )

    ownership = metadata["ownership"]
    update_technical_owners(ownership["technical_owners"])
    update_owner(ownership["product_owner"], "Product owner")
    ownership["delivery_team"] = prompt("Delivery team", ownership["delivery_team"])

    lifecycle = metadata["lifecycle"]
    lifecycle["state"] = prompt(
        "Lifecycle state", lifecycle["state"], ("prototype", "active", "maintenance", "archived")
    )
    update_related_repositories(metadata["links"]["related_repositories"])


def replace_file(path, content):
    """Write the completed contents before replacing the original file."""
    mode = stat.S_IMODE(path.stat().st_mode)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
        temporary_path = Path(temporary.name)
        try:
            temporary.write(content.encode("utf-8"))
            temporary.close()
            temporary_path.chmod(mode)
            temporary_path.replace(path)
        finally:
            temporary_path.unlink(missing_ok=True)


def main():
    try:
        from ruamel.yaml import YAML
        from ruamel.yaml.error import YAMLError
    except ImportError:
        print("Install the YAML dependency with python3 -m pip install ruamel.yaml", file=sys.stderr)
        return 1

    readme_path = ROOT / "README.md"
    metadata_path = ROOT / "spc-meta.yml"
    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.indent(mapping=2, sequence=4, offset=2)

    try:
        readme = readme_path.read_bytes().decode("utf-8")
        metadata_text = metadata_path.read_bytes().decode("utf-8")
        metadata = yaml.load(metadata_text)
        original_metadata = yaml.load(metadata_text)

        print("Press Enter at any prompt to keep the current value or skip the action.")
        new_readme = update_readme(readme)
        update_metadata(metadata)

        changes = {}
        if new_readme != readme:
            changes[readme_path] = new_readme
        if metadata != original_metadata:
            output = StringIO()
            yaml.dump(metadata, output)
            changes[metadata_path] = output.getvalue()
    except (EOFError, KeyboardInterrupt):
        print("\nSetup cancelled. No files were written.", file=sys.stderr)
        return 1
    except (OSError, ValueError, KeyError, TypeError, YAMLError) as error:
        print(f"Could not prepare the starter files: {error}", file=sys.stderr)
        return 1

    for path, content in changes.items():
        try:
            replace_file(path, content)
        except OSError as error:
            print(f"Could not update {path.name}: {error}", file=sys.stderr)
            return 1
        print(f"Updated {path.name}.")

    if not changes:
        print("No changes to save.")
    print("You can run this helper again at any time.")
    print("Delete scripts/setup_project.py once you no longer need it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
