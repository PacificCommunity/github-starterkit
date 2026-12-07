import tempfile
import unittest
from pathlib import Path

from scripts.validate_repository import validate_repository


METADATA = """\
repository:
  name: fisheries-portal
  type: product
ownership:
  technical_owners:
    - role: Engineering Lead
  product_owner:
    role: Fisheries Lead
  delivery_team: Fisheries
lifecycle:
  state: active
links:
  related_repositories: [ainsofs-spc/shared-data]
"""


class RepositoryStandardsTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.write("README.md", "# Fisheries portal")
        self.write("spc-meta.yml", METADATA)

    def write(self, filename, content):
        (self.root / filename).write_text(content, encoding="utf-8")

    def validate(self, visibility="private", owner="ainsofs-spc", name="fisheries-portal"):
        return "\n".join(validate_repository(self.root, owner, name, visibility))

    def test_private_repository_passes_without_public_files(self):
        self.assertEqual(self.validate(), "")

    def test_public_repository_requires_completed_policy_files(self):
        errors = self.validate("public")
        self.assertIn("CONTRIBUTING.md", errors)
        self.assertIn("SECURITY.md", errors)
        self.write("CONTRIBUTING.md", "Open a pull request with tests.")
        self.write("SECURITY.md", "Report privately to <approved security contact or private reporting channel>.")
        self.assertIn("replace the starter contact", self.validate("public"))
        self.write("SECURITY.md", "Report privately to security@example.org.")
        self.assertEqual(self.validate("public"), "")

    def test_invalid_yaml_and_missing_files(self):
        self.write("spc-meta.yml", "repository: [")
        (self.root / "README.md").unlink()
        errors = self.validate()
        self.assertIn("README.md", errors)
        self.assertIn("invalid YAML", errors)
        (self.root / "spc-meta.yml").unlink()
        self.assertIn("spc-meta.yml", self.validate())

    def test_invalid_metadata_and_repository_identity(self):
        self.write(
            "spc-meta.yml",
            METADATA.replace("type: product", "type: []")
            .replace("state: active", "state: unknown")
            .replace("[ainsofs-spc/shared-data]", "[42]")
            .replace("Engineering Lead", "<role name>"),
        )
        errors = self.validate(owner="other-org", name="Fisheries_Portal")
        for field in (
            "organisation", "GitHub repository name", "repository.name", "repository.type",
            "lifecycle.state", "technical_owners", "related_repositories",
        ):
            with self.subTest(field=field):
                self.assertIn(field, errors)

    def test_lifecycle_ownership_requirements(self):
        for state in ("prototype", "active", "maintenance", "archived"):
            with self.subTest(state=state):
                self.write(
                    "spc-meta.yml",
                    METADATA.replace("state: active", f"state: {state}")
                    .replace("role: Fisheries Lead", 'role: "<role name>"')
                    .replace("delivery_team: Fisheries", 'delivery_team: ""'),
                )
                errors = self.validate()
                if state in ("active", "maintenance"):
                    self.assertIn("product_owner.role", errors)
                    self.assertIn("delivery_team", errors)
                else:
                    self.assertEqual(errors, "")

    def test_guide_and_placeholders_are_allowed_for_starter_only(self):
        self.write("START-HERE.md", "# Setup guide")
        self.write("README.md", "# Project Name")
        self.write("CONTRIBUTING.md", "# Contributing")
        self.write("SECURITY.md", "<approved security contact or private reporting channel>")
        self.write(
            "spc-meta.yml",
            METADATA.replace("name: fisheries-portal", 'name: "<repository-name>"')
            .replace("role: Engineering Lead", 'role: "<role name>"'),
        )
        self.assertEqual(self.validate(name="github-starterkit"), "")
        errors = self.validate("public")
        for field in ("START-HERE.md", "README.md", "repository.name", "technical_owners", "SECURITY.md"):
            with self.subTest(field=field):
                self.assertIn(field, errors)
        self.assertIn("START-HERE.md", self.validate(owner="other-org", name="github-starterkit"))
