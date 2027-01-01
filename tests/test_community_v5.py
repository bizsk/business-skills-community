"""Regressions against the exact tracked hybrid snapshot; no model calls."""
import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import community_v4 as v4
import community_v5 as v5
from validate_community import validate, staged_entries

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/hello-world/SKILL.md"
LIC = "skills/hello-world/LICENSE.md"


class HybridTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = staged_entries(ROOT)

    def setUp(self):
        self.entries = dict(self.baseline)
        self.policy = v4.read_json(self.entries[v4.POLICY][1])

    def put(self, path, raw, mode="100644"):
        self.entries[path] = (mode, raw)

    def refresh(self):
        self.put(v4.POLICY, v4.json_bytes(self.policy))

    def fail(self):
        self.assertTrue(validate(self.entries))

    def test_exact_snapshot(self):
        self.assertEqual(validate(self.entries), [])
        self.assertEqual(len(self.policy["loose"]), 29)

    def test_missing_loose(self):
        del self.entries[SKILL]
        self.fail()

    def test_extra_loose(self):
        self.put("skills/hello-world/references/extra.md", b"unapproved")
        self.fail()

    def test_extra_executable(self):
        self.put("skills/hello-world/run.py", b"pass", "100755")
        self.fail()

    def test_symlink(self):
        self.put(SKILL, b"other.md", "120000")
        self.fail()

    def test_executable_bit(self):
        self.put(SKILL, self.entries[SKILL][1], "100755")
        self.fail()

    def test_changed_loose(self):
        self.put(SKILL, self.entries[SKILL][1] + b"\nChanged")
        self.fail()

    def test_changed_loose_and_policy(self):
        raw = self.entries[SKILL][1] + b"\nChanged"
        self.put(SKILL, raw)
        self.policy["loose"][SKILL] = v4.digest(raw)
        self.refresh()
        self.fail()

    def test_dependency_manifest_even_with_updated_policy(self):
        raw = v5.MANIFEST.replace(b"apm: []", b"apm: [unreviewed/package]")
        self.put("apm.yml", raw)
        self.policy["loose"]["apm.yml"] = v4.digest(raw)
        self.refresh()
        self.fail()

    def test_changed_license(self):
        self.put(LIC, self.entries[LIC][1] + b"change")
        self.fail()

    def test_reapproved_skill_not_allowed(self):
        self.policy["skills"]["hello-world"]["files"]["SKILL.md"] = "0"*64
        self.policy["loose"][SKILL] = "0"*64
        self.refresh()
        self.fail()

    def test_downgrade_to_schema4_rejects_loose(self):
        self.policy.pop("loose")
        self.policy["schema"] = 4
        self.refresh()
        self.fail()

    def test_version_collision(self):
        self.policy["version"] = "0.2.0"
        self.refresh()
        self.fail()

    def test_bad_archive_even_with_updated_policy(self):
        path = f"dist/business-skills-community-{v5.VERSION}.zip"
        raw = self.entries[path][1] + b"trailer"
        self.put(path, raw)
        self.policy["archives"][path]["sha256"] = v4.digest(raw)
        self.put(v4.RECEIPT, v4.checksum_receipt(self.policy["archives"]))
        self.refresh()
        self.fail()

    def test_missing_user_guide(self):
        del self.entries["docs/install-and-use-skills.md"]
        self.fail()

    def test_extra_documentation_not_allowlisted(self):
        self.put("docs/private.md", b"unapproved")
        self.fail()

    def test_guide_rejects_control_character(self):
        self.put("docs/install-and-use-skills.md", b"invalid\x00")
        self.fail()

    def test_unrecognized_infrastructure(self):
        self.put("private.md", b"fixture")
        self.fail()


if __name__ == "__main__":
    unittest.main()
