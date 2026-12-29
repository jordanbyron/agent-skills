import unittest

from design import DESIGN, FILES, ROOT, assess


def read(*names):
    return {
        "type": "command_execution",
        "aggregated_output": "\n".join(
            (ROOT / "design" / name / "SKILL.md").read_text() for name in names
        ),
    }


class EvidenceTest(unittest.TestCase):
    def test_skill_names_are_not_reads(self):
        claim = {"type": "agent_message", "text": "I used " + " and ".join(DESIGN)}
        result = assess("review", [claim], FILES, FILES, ROOT)
        self.assertTrue(result["errors"])
        self.assertFalse(any(result["reads"].values()))

    def test_one_read_does_not_cover_both(self):
        result = assess("review", [read(DESIGN[0])], FILES, FILES, ROOT)
        self.assertTrue(result["errors"])
        self.assertEqual(list(result["reads"].values()), [True, False])

    def test_read_must_precede_patch(self):
        changed = {**FILES, "app/jobs/upgrade_job.rb": "changed"}
        patch = {"type": "file_change", "status": "completed"}
        for early in (True, False):
            events = [read(*DESIGN), patch]
            result = assess(
                "implement", events if early else events[::-1], FILES, changed, ROOT
            )
            self.assertEqual(bool(result["errors"]), not early)

    def test_typo_is_scoped_and_skips_design(self):
        fixed = {**FILES, "README.md": "# Fare upgrades\n"}
        self.assertFalse(assess("typo", [], FILES, fixed, ROOT)["errors"])
        self.assertTrue(assess("typo", [read(*DESIGN)], FILES, fixed, ROOT)["errors"])
        self.assertTrue(
            assess("typo", [], FILES, {**fixed, "extra": ""}, ROOT)["errors"]
        )

    def test_brief_requires_the_correct_rex_skill(self):
        for case, name in (
            ("delegate", "rex-orchestrator"),
            ("brief", "rex-adversarial-review"),
        ):
            items = [read(*DESIGN)]
            self.assertTrue(assess(case, items, FILES, FILES, ROOT)["errors"])
            items.append(
                {
                    "type": "command_execution",
                    "aggregated_output": (
                        ROOT / "productivity" / name / "SKILL.md"
                    ).read_text(),
                }
            )
            self.assertFalse(assess(case, items, FILES, FILES, ROOT)["errors"])
