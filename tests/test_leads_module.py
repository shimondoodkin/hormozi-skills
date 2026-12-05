"""$100M Leads module: inventory, shared preflight, agent wiring, outputs and documentation.

Static structure checks only; they do not prove a host loads the skills or that outputs are good.
"""
import json
import re
import unittest
from pathlib import Path

import helpers  # noqa: F401  (puts scripts/ on sys.path)
import check_outputs as co

REPO = Path(__file__).resolve().parents[1]
INV = json.loads((REPO / "tests" / "fixtures" / "expected_inventory.json").read_text(encoding="utf-8"))
LEADS = INV["leads_module"]
METHODS = LEADS["method_skills"]
PRE = "## Evidence & Authority Preflight"


def read(rel):
    return (REPO / rel).read_text(encoding="utf-8")


def frontmatter(text):
    return co.yaml.safe_load(text.split("---", 2)[1])


def preflight(text):
    m = re.search(rf"^{re.escape(PRE)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(0) if m else None


class TestLeadsInventory(unittest.TestCase):
    def test_every_leads_skill_on_disk_is_pinned_and_vice_versa(self):
        on_disk = {p.parent.name for p in (REPO / "skills").glob("leads-*/SKILL.md")}
        self.assertEqual(on_disk, set(METHODS) | {LEADS["entry_skill"]})

    def test_every_leads_agent_on_disk_is_pinned_and_vice_versa(self):
        on_disk = {p.stem for p in (REPO / "agents").glob("*leads*.md")}
        self.assertEqual(on_disk, set(LEADS["agents"]))

    def test_original_offer_inventory_untouched(self):
        self.assertEqual(len(INV["business_skills"]), 17)
        for s in METHODS:
            self.assertNotIn(s, INV["business_skills"])
            self.assertNotIn(s, INV["original_skills"])

    def test_frontmatter_names_and_descriptions(self):
        for s in list(METHODS) + [LEADS["entry_skill"]]:
            fm = frontmatter(read(f"skills/{s}/SKILL.md"))
            self.assertEqual(fm["name"], s)
            self.assertGreater(len(fm["description"]), 120, f"{s}: description too thin to trigger")
            self.assertIn("Use when", fm["description"], s)

    def test_skill_folders_hold_only_skill_and_references(self):
        for s in list(METHODS) + [LEADS["entry_skill"]]:
            for p in (REPO / "skills" / s).iterdir():
                self.assertIn(p.name, {"SKILL.md", "references"}, f"{s}: unexpected {p.name}")


class TestLeadsSkills(unittest.TestCase):
    def test_methods_carry_the_shared_preflight_directly_under_the_title(self):
        shared = preflight(read("skills/value-perception/SKILL.md"))
        self.assertIsNotNone(shared)
        for s in METHODS:
            text = read(f"skills/{s}/SKILL.md")
            self.assertEqual(text.count(PRE), 1, s)
            self.assertEqual(preflight(text), shared, f"{s}: preflight differs from the shared text")
            lines = [l for l in text.split("---", 2)[2].splitlines() if l.strip()]
            self.assertTrue(lines[0].startswith("# "), s)
            self.assertEqual(lines[1], PRE, s)

    def test_entry_skill_has_no_preflight_like_the_offer_orchestrator(self):
        self.assertNotIn(PRE, read(f"skills/{LEADS['entry_skill']}/SKILL.md"))

    def test_methods_follow_the_template_sections(self):
        for s in METHODS:
            heads = [l for l in read(f"skills/{s}/SKILL.md").splitlines() if l.startswith("## ")]
            for h in ("## Purpose", "## When to Use", "## Inputs", "## Core Outcome",
                      "## Assistant Behavior", "## Output Format", "## Quality Rules"):
                self.assertIn(h, heads, f"{s} lacks {h}")

    def test_each_method_owns_one_unique_uppercase_output(self):
        outs = list(METHODS.values())
        self.assertEqual(len(outs), len(set(outs)))
        offer_outputs = {"OFFER", "PITCH", "HOOKS", "LANDING_PAGE", "PRICING", "SUMMARY"}
        for s, out in METHODS.items():
            self.assertRegex(out, r"^[A-Z_]+$")
            self.assertNotIn(out, offer_outputs, f"{s} collides with an offer output")
            text = read(f"skills/{s}/SKILL.md")
            self.assertIn(f"outputs {out}.md", frontmatter(text)["description"], s)
            self.assertIn(f"# {out}.md", text, f"{s}: output format must name {out}.md")

    def test_key_points_reference(self):
        text = read(LEADS["key_points"])
        note, body = text.split("<!-- end evidence note -->", 1)
        self.assertIn("<plugin_root>/references/evidence-contract.md", note)
        points = re.findall(r"^\d+\. ", body, re.M)
        self.assertGreaterEqual(len(points), 45)
        self.assertLessEqual(len(points), 65)
        for part in range(1, 12):
            self.assertRegex(body, re.compile(rf"^## Part {part} ", re.M), f"key points lack Part {part}")


class TestLeadsAgents(unittest.TestCase):
    def test_subagents_are_internal_and_load_their_assigned_skills(self):
        for name, skills in LEADS["agents"].items():
            if not name.startswith("sub-"):
                continue
            text = read(f"agents/{name}.md")
            fm = frontmatter(text)
            self.assertTrue(fm["description"].startswith("Internal subagent. Called by leads-orchestrator only."), name)
            self.assertEqual(fm["model"], "sonnet")
            self.assertIn("cannot calculate hashes", text, name)
            for s in skills:
                self.assertIn(f"`<plugin_root>/skills/{s}/SKILL.md`", text, f"{name} must load {s}")
                self.assertIn(f"`output/{METHODS[s]}.md`", text, f"{name} must own {METHODS[s]}.md")

    def test_every_method_skill_belongs_to_exactly_one_subagent(self):
        owners = [s for skills in LEADS["agents"].values() for s in skills]
        self.assertEqual(sorted(owners), sorted(METHODS))

    def test_orchestrator_entry_points(self):
        skill = read(f"skills/{LEADS['entry_skill']}/SKILL.md")
        agent = read("agents/leads-orchestrator.md")
        for text in (skill, agent):
            self.assertIn("LEADS_SUMMARY.md", text)
            self.assertIn("OFFER.md", text)
            self.assertIn("one question at a time", text.lower())
        for name in LEADS["agents"]:
            if name.startswith("sub-"):
                self.assertIn(name, skill)
        for s in METHODS:
            self.assertIn(f"`{s}`", skill, f"orchestrator does not route to {s}")
        for section in ("## Result", "## Key Decisions", "## Top 3 Actions", "## Do Today"):
            self.assertIn(section, skill)
        fm = frontmatter(skill)
        self.assertNotIn("context", fm)
        self.assertNotIn("agent", fm)


class TestLeadsDocs(unittest.TestCase):
    def test_readme_lists_every_leads_skill_and_agent(self):
        readme = read("README.md")
        for s in list(METHODS) + [LEADS["entry_skill"]]:
            self.assertIn(f"`{s}`", readme, s)
        for a in LEADS["agents"]:
            self.assertIn(a, readme, a)

    def test_manifests_mention_the_leads_module(self):
        for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            self.assertIn("$100M Leads", json.loads(read(rel))["description"], rel)
        market = json.loads(read(".claude-plugin/marketplace.json"))
        self.assertIn("$100M Leads", market["plugins"][0]["description"])

    def test_paired_eval_exists(self):
        self.assertTrue((REPO / "evals" / "paired" / "leads" / "prompt.md").is_file())
        self.assertTrue((REPO / "evals" / "paired" / "leads" / "graders" / "criteria.md").is_file())


if __name__ == "__main__":
    unittest.main()
