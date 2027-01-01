"""Hybrid 0.3.0: pin the reviewed inventory of three exact skill versions.

This format is intentionally version-specific. New skills or versions require a
new reviewed policy and validator; a modified allowlist alone cannot add files.
"""
import zipfile
import community_v4 as v4

VERSION = "0.3.0"
SOURCE_SKILLS_DIGEST = "d2967311b7b03b1aab847b21e41ef924a20ee993cfc9b6a761baacd92caa4f9b"
MANIFEST = b"""name: business-skills-community
version: 0.3.0
description: Free-to-use critical thinking, editorial image and reasoning skills for professional work.
author: Robbrecht van Amerongen
license: Free Community License 1.0
dependencies:
  apm: []
  mcp: []
"""


def loose_inventory(skills):
    v4.require(v4.digest(v4.json_bytes(skills)) == SOURCE_SKILLS_DIGEST,
               "Skill inventory differs from the frozen reviewed source")
    expected = {"apm.yml": v4.digest(MANIFEST)}
    for slug, spec in sorted(skills.items()):
        prefix = f"skills/{slug}/"
        expected.update({prefix + path: sha for path, sha in spec["files"].items()})
        expected[prefix + "LICENSE.md"] = v4.LICENSE_SHA
    v4.require(len(expected) == 36, "Invalid hybrid inventory")
    return expected


def verify_payload(entries):
    """Reuse all archive checks and add exact pinned loose-file equivalence."""
    v4.require(len(entries[v4.POLICY]) <= v4.MAX_FILE, "Oversized policy")
    policy = v4.read_json(entries[v4.POLICY])
    v4.require(isinstance(policy, dict) and set(policy) ==
               {"schema", "version", "license_sha256", "skills", "archives", "loose"}
               and type(policy["schema"]) is int and policy["schema"] == 6
               and policy["version"] == VERSION
               and policy["license_sha256"] == v4.LICENSE_SHA, "Invalid hybrid policy")
    expected = loose_inventory(policy["skills"])
    v4.require(policy["loose"] == expected, "Unexpected loose inventory or digest")
    layouts = v4.inventory(policy["skills"], VERSION)
    v4.require(set(entries) == set(layouts) | set(expected) |
               {"LICENSE.md", v4.POLICY, v4.RECEIPT}, "Unexpected or missing hybrid payload")
    # Keep the entire v4 archive validator unchanged; only the additional,
    # already validated loose inventory is removed from this projection.
    archive_policy = {k: value for k, value in policy.items() if k != "loose"}
    archive_policy["schema"] = 4
    archive_entries = {p: raw for p, raw in entries.items() if p not in expected}
    archive_entries[v4.POLICY] = v4.json_bytes(archive_policy)
    v4.verify_payload(archive_entries)
    apm_path = f"dist/business-skills-community-{VERSION}.zip"
    bundle = v4.open_archive(entries[apm_path], policy["archives"][apm_path], layouts[apm_path])
    for path, sha in expected.items():
        raw = entries[path]
        v4.scan(raw)
        v4.require(v4.digest(raw) == sha and
                   raw == (MANIFEST if path == "apm.yml" else bundle[path]),
                   "Loose file differs from approved content")
    return policy


def validate_snapshot(entries, infrastructure):
    try:
        v4.require(all(mode == "100644" and len(raw) <= v4.MAX_FILE
                       for mode, raw in entries.values()), "Unsupported tracked mode or size")
        v4.require(set(infrastructure) <= set(entries), "Missing infrastructure")
        payload = {p: raw for p, (_, raw) in entries.items()
                   if p not in set(infrastructure) - {"LICENSE.md", v4.POLICY}}
        verify_payload(payload)
        return []
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile,
            RuntimeError, NotImplementedError, OverflowError, AttributeError):
        return ["Community v6 payload or tracked inventory invalid; inspect privately."]
