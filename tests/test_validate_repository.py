import tempfile
import unittest
from pathlib import Path

from ruamel.yaml import YAML

from scripts.validate_repository import validate_repository


FIXTURE_PATH = Path(__file__).with_name("repository_standards_cases.yml")


class RepositoryStandardsTests(unittest.TestCase):
    def test_repository_standards(self):
        yaml = YAML(typ="safe")
        fixtures = yaml.load(FIXTURE_PATH)
        defaults = fixtures["defaults"]

        for case in fixtures["cases"]:
            with self.subTest(case=case["id"]), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                repository = defaults["repository"] | case.get("repository", {})
                files = {
                    "README.md": f"# {repository['name']}\n\n{repository['description']}\n",
                    **case.get("files", {}),
                }
                metadata = fixtures["metadata"][case.get("metadata", defaults["metadata"])]
                if isinstance(metadata, str):
                    files["spc-meta.yml"] = metadata
                elif metadata is not None:
                    with (root / "spc-meta.yml").open("w", encoding="utf-8") as stream:
                        yaml.dump(metadata, stream)

                for filename, content in files.items():
                    if content is not None:
                        (root / filename).write_text(content, encoding="utf-8")

                errors = validate_repository(
                    root, repository["owner"], repository["name"], repository["visibility"]
                )
                expected = case["expected_errors"]
                self.assertEqual(len(errors), len(expected), errors)
                for prefix in expected:
                    self.assertTrue(any(error.startswith(prefix) for error in errors), (prefix, errors))
