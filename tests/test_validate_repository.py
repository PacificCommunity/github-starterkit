import tempfile
import unittest
from pathlib import Path

from ruamel.yaml import YAML

from scripts.validate_repository import validate_repository

NAME = "fisheries-portal"
PUBLIC_FILES = {
    "CONTRIBUTING.md": "Open a pull request with tests.",
    "SECURITY.md": "Report security issues privately to security@example.org.",
}
STARTER_FILES = {
    "README.md": "# Project Name",
    "CONTRIBUTING.md": "# Contributing",
    "SECURITY.md": "<approved security contact or private reporting channel>",
    "START-HERE.md": "# Setup guide",
}


def project_metadata(state="active", kind="product"):
    ownership = {"technical_owners": [{"role": "Engineering Lead"}]}
    metadata = {
        "repository": {"name": NAME, "type": kind},
        "ownership": ownership,
        "lifecycle": {"state": state},
    }
    if state in ("active", "maintenance"):
        ownership.update(product_owner={"role": "Fisheries Lead"}, delivery_team="Fisheries")
        metadata["links"] = {
            "related_repositories": ["pacificcommunity/shared-data"] if state == "active" else []
        }
    return metadata


class RepositoryStandardsTests(unittest.TestCase):
    def assert_repository(self, expected=(), files=None, **repository):
        context = {"owner": "pacificcommunity", "name": NAME, "visibility": "private"}
        context.update(repository)
        contents = {
            "README.md": f"# {context['name']}\n\nA portal for fisheries data and reports.\n",
            "spc-meta.yml": project_metadata(),
        }
        contents.update(files or {})
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for filename, content in contents.items():
                if content is None:
                    continue
                path = root / filename
                if isinstance(content, str):
                    path.write_text(content, encoding="utf-8")
                else:
                    with path.open("w", encoding="utf-8") as stream:
                        YAML(typ="safe").dump(content, stream)
            errors = validate_repository(root, **context)

        self.assertEqual(len(errors), len(expected), errors)
        for prefix in expected:
            self.assertTrue(any(error.startswith(prefix) for error in errors), (prefix, errors))

    def test_supported_project_combinations(self):
        for visibility in ("public", "private", "internal"):
            for state, kind in (
                ("active", "product"),
                ("maintenance", "product"),
                ("prototype", "shared"),
                ("archived", "platform"),
            ):
                with self.subTest(visibility=visibility, state=state):
                    files = {"spc-meta.yml": project_metadata(state, kind)}
                    if visibility == "public":
                        files.update(PUBLIC_FILES)
                    self.assert_repository(files=files, visibility=visibility)

    def test_github_context(self):
        self.assert_repository(owner="PacificCommunity")
        self.assert_repository(("GitHub repository visibility:",), visibility="unknown")
        self.assert_repository(("spc-meta.yml: repository.name",), name="fisheries-reports")
        for name in ("Fisheries_Portal", "fisheries--portal"):
            with self.subTest(name=name):
                self.assert_repository(
                    ("GitHub repository name:", "spc-meta.yml: repository.name"), name=name
                )

    def test_public_policies(self):
        self.assert_repository(("CONTRIBUTING.md:", "SECURITY.md:"), visibility="public")
        self.assert_repository(
            ("CONTRIBUTING.md:",),
            files=PUBLIC_FILES | {"CONTRIBUTING.md": " "},
            visibility="public",
        )
        self.assert_repository(
            ("SECURITY.md:",),
            files=PUBLIC_FILES | {"SECURITY.md": None},
            visibility="public",
        )
        self.assert_repository(
            ("SECURITY.md: replace the starter contact",),
            files=PUBLIC_FILES | {"SECURITY.md": STARTER_FILES["SECURITY.md"]},
            visibility="public",
        )

    def test_required_root_files(self):
        for content in (None, " "):
            with self.subTest(content=content):
                self.assert_repository(
                    ("README.md:", "spc-meta.yml:"),
                    files={"README.md": content, "spc-meta.yml": content},
                )

    def test_inherited_readme(self):
        for readme, message in (
            ("# Project Name", "replace the starter title and description"),
            ("<!-- spc-starter-kit-readme -->", "replace the starter kit README"),
            (
                "# Fisheries Portal\n\nShort description of the repository, including:",
                "replace the starter title and description",
            ),
        ):
            with self.subTest(readme=readme):
                self.assert_repository((f"README.md: {message}",), files={"README.md": readme})

    def test_technical_owners(self):
        metadata = project_metadata("prototype", "shared")
        metadata["ownership"]["technical_owners"] = [
            None,
            {"role": " "},
            {"role": "Engineering Lead", "name": "Alex Example"},
        ]
        self.assert_repository(files={"spc-meta.yml": metadata})

        for owners in (
            [],
            [{"name": "Alex Example"}, {"role": 42}, {"role": "<role name>"}],
            {"role": "Engineering Lead"},
        ):
            with self.subTest(owners=owners):
                metadata["ownership"]["technical_owners"] = owners
                self.assert_repository(
                    ("spc-meta.yml: ownership.technical_owners",), files={"spc-meta.yml": metadata}
                )

    def test_active_and_maintenance_require_product_owner_and_team(self):
        metadata = project_metadata()
        metadata["ownership"] = {}
        self.assert_repository(
            (
                "spc-meta.yml: ownership.technical_owners",
                "spc-meta.yml: ownership.product_owner.role",
                "spc-meta.yml: ownership.delivery_team",
            ),
            files={"spc-meta.yml": metadata},
        )
        metadata = project_metadata("maintenance")
        metadata["ownership"].update(
            product_owner={"role": "<role name>"},
            delivery_team="<team | programme | project | division>",
        )
        self.assert_repository(
            ("spc-meta.yml: ownership.product_owner.role", "spc-meta.yml: ownership.delivery_team"),
            files={"spc-meta.yml": metadata},
        )

    def test_metadata_enums(self):
        metadata = project_metadata("prototype")
        metadata["repository"]["type"] = []
        metadata["lifecycle"]["state"] = "unknown"
        self.assert_repository(
            ("spc-meta.yml: repository.type", "spc-meta.yml: lifecycle.state"),
            files={"spc-meta.yml": metadata},
        )

    def test_metadata_sections(self):
        missing_fields = (
            "spc-meta.yml: repository.name",
            "spc-meta.yml: repository.type",
            "spc-meta.yml: lifecycle.state",
            "spc-meta.yml: ownership.technical_owners",
        )
        self.assert_repository(missing_fields, files={"spc-meta.yml": {}})
        self.assert_repository(
            missing_fields
            + tuple(
                f"spc-meta.yml: {section} must be a mapping"
                for section in ("repository", "lifecycle", "ownership", "links")
            ),
            files={
                "spc-meta.yml": {
                    "repository": [],
                    "ownership": None,
                    "lifecycle": False,
                    "links": "invalid",
                },
            },
        )

    def test_related_repositories(self):
        metadata = project_metadata()
        for related in (["pacificcommunity/shared-data", " ", 42], "pacificcommunity/shared-data"):
            with self.subTest(related=related):
                metadata["links"]["related_repositories"] = related
                self.assert_repository(
                    ("spc-meta.yml: links.related_repositories",), files={"spc-meta.yml": metadata}
                )

    def test_invalid_yaml(self):
        for content in ("repository: [", "repository:\n  name: fisheries-portal\n  name: duplicate"):
            with self.subTest(content=content):
                self.assert_repository(("spc-meta.yml: invalid YAML",), files={"spc-meta.yml": content})
        self.assert_repository(
            ("spc-meta.yml: expected a mapping at the root",),
            files={"spc-meta.yml": ["repository", "ownership"]},
        )

    def test_starter_kit_exception(self):
        metadata = project_metadata("prototype")
        metadata["repository"]["name"] = "<repository-name>"
        metadata["ownership"]["technical_owners"] = [{"role": "<role name>"}]
        files = STARTER_FILES | {"spc-meta.yml": metadata}
        self.assert_repository(files=files, owner="PacificCommunity", name="github-starterkit")

        expected = (
            "README.md: replace the starter title and description",
            "START-HERE.md:",
            "spc-meta.yml: repository.name",
            "spc-meta.yml: ownership.technical_owners",
        )
        self.assert_repository(
            expected + ("SECURITY.md: replace the starter contact",),
            files=files,
            visibility="public",
        )
        self.assert_repository(
            expected + ("GitHub organisation:",),
            files=files,
            owner="another-org",
            name="github-starterkit",
        )
        self.assert_repository(("START-HERE.md:",), files={"START-HERE.md": "# Setup guide"})
