"""$100M Money Models module: inventory, shared preflight, one owner per output, wiring and packaging."""
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INV = json.loads((REPO / "tests" / "fixtures" / "expected_inventory.json").read_text(encoding="utf-8"))
MM = INV["money_model_skills"]          # skill name -> output file name
AGENTS = INV["money_model_agents"]
ORCH = "money-model-orchestrator"
KEY_POINTS = REPO / "skills" / ORCH / "references" / "money-models-key-points.md"
PRE = "## Evidence & Authority Preflight"


def read(rel):
    return (REPO / rel).read_text(encoding="utf-8")


def frontmatter(text):
    import yaml
    return yaml.safe_load(text.split("---", 2)[1])


def preflight(text):
    m = re.search(rf"^{re.escape(PRE)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(0) if m else None


class TestInventory(unittest.TestCase):
    def test_skill_and_agent_counts(self):
        self.assertGreaterEqual(len(MM), 9)
        self.assertLessEqual(len(MM), 13)
        self.assertIn(ORCH, AGENTS)
        subs = [a for a in AGENTS if a.startswith("sub-mm-")]
        self.assertTrue(3 <= len(subs) <= 4, subs)

    def test_every_listed_skill_and_agent_exists_with_matching_name(self):
        for s in list(MM) + [ORCH]:
            fm = frontmatter(read(f"skills/{s}/SKILL.md"))
            self.assertEqual(fm["name"], s)
            self.assertTrue(str(fm.get("description", "")).strip(), s)
        for a in AGENTS:
            fm = frontmatter(read(f"agents/{a}.md"))
            self.assertEqual(fm["name"], a)
            self.assertEqual(fm["model"], "sonnet")
            self.assertIn("tools", fm)

    def test_no_unlisted_mm_skill_or_agent(self):
        have_s = {p.parent.name for p in (REPO / "skills").glob("mm-*/SKILL.md")}
        have_a = {p.stem for p in (REPO / "agents").glob("sub-mm-*.md")}
        self.assertEqual(have_s, set(MM))
        self.assertEqual(have_a, {a for a in AGENTS if a.startswith("sub-mm-")})

    def test_skill_folders_hold_only_skill_and_references(self):
        for s in list(MM) + [ORCH]:
            for p in (REPO / "skills" / s).iterdir():
                self.assertIn(p.name, {"SKILL.md", "references"}, f"{s}: unexpected {p.name}")


class TestSkillShape(unittest.TestCase):
    def test_every_mm_skill_carries_the_shared_preflight_verbatim(self):
        shared = preflight(read("skills/pricing-strategy/SKILL.md"))
        self.assertIsNotNone(shared)
        for s in MM:
            text = read(f"skills/{s}/SKILL.md")
            self.assertEqual(text.count(PRE), 1, s)
            self.assertEqual(preflight(text), shared, f"{s}: preflight drifted from the shared text")

    def test_preflight_sits_directly_under_the_title(self):
        for s in MM:
            body = read(f"skills/{s}/SKILL.md").split("---", 2)[2].lstrip()
            lines = [l for l in body.splitlines() if l.strip()]
            self.assertTrue(lines[0].startswith("# "), s)
            self.assertEqual(lines[1], PRE, s)

    def test_template_sections_present(self):
        for s in MM:
            text = read(f"skills/{s}/SKILL.md")
            for h in ("## Purpose", "## When to Use", "## Inputs", "## Core Outcome",
                      "## Assistant Behavior", "## Output Format", "## Quality Rules"):
                self.assertIn(h, text, f"{s} lacks {h}")

    def test_description_names_its_output_file(self):
        for s, out in MM.items():
            fm = frontmatter(read(f"skills/{s}/SKILL.md"))
            self.assertIn(out, fm["description"], s)
            self.assertRegex(out, r"^[A-Z_]+\.md$")

    def test_one_owner_per_output(self):
        self.assertEqual(len(set(MM.values())), len(MM))
        for s, out in MM.items():
            for other in MM:
                if other != s:
                    self.assertNotIn(f"# {out}", read(f"skills/{other}/SKILL.md"), f"{other} writes {out}")

    def test_orchestrator_skill_has_no_preflight_and_runs_in_main_conversation(self):
        text = read(f"skills/{ORCH}/SKILL.md")
        fm = frontmatter(text)
        self.assertNotIn("context", fm)
        self.assertNotIn("agent", fm)
        self.assertNotIn(PRE, text)


class TestWiring(unittest.TestCase):
    def test_each_mm_skill_is_loaded_by_exactly_one_stage_subagent(self):
        owners = {s: [] for s in MM}
        for a in AGENTS:
            if not a.startswith("sub-mm-"):
                continue
            text = read(f"agents/{a}.md")
            self.assertIn(f"Internal subagent. Called by {ORCH} only.", text, a)
            self.assertIn("cannot calculate hashes", text, a)
            for s in re.findall(r"`<plugin_root>/skills/([\w-]+)/SKILL.md`", text):
                self.assertTrue((REPO / "skills" / s / "SKILL.md").exists(), f"{a} -> {s}")
                if s in owners:
                    owners[s].append(a)
        for s, who in owners.items():
            self.assertEqual(len(who), 1, f"{s} loaded by {who}")

    def test_subagent_write_sets_match_their_skills_outputs(self):
        for a in AGENTS:
            if not a.startswith("sub-mm-"):
                continue
            text = read(f"agents/{a}.md")
            for s in re.findall(r"`<plugin_root>/skills/(mm-[\w-]+)/SKILL.md`", text):
                self.assertIn(f"`output/{MM[s]}`", text, f"{a} does not declare {MM[s]}")

    def test_orchestrator_entry_points_share_the_contract(self):
        skill = read(f"skills/{ORCH}/SKILL.md")
        agent = read(f"agents/{ORCH}.md")
        self.assertIn(f"`<plugin_root>/skills/{ORCH}/SKILL.md`", agent)
        for needle in ("MONEY_MODEL_SUMMARY.md", "one question at a time", "unknown",
                       "<plugin_root>/references/commercial-feasibility.md", "owner approval",
                       "money-models-key-points.md", "OFFER.md", "PRICING.md"):
            self.assertIn(needle, skill, needle)
        for a in AGENTS:
            if a.startswith("sub-mm-"):
                self.assertIn(a, skill, f"orchestrator never routes to {a}")

    def test_key_points_reference(self):
        text = KEY_POINTS.read_text(encoding="utf-8")
        points = re.findall(r"^\d+\. ", text, re.M)
        self.assertTrue(45 <= len(points) <= 70, len(points))
        self.assertGreaterEqual(len(re.findall(r"^## Part ", text, re.M)), 8)
        self.assertIn("<plugin_root>/references/evidence-contract.md", text)


class TestPackaging(unittest.TestCase):
    def test_readme_lists_every_mm_skill_agent_and_output(self):
        readme = read("README.md")
        for name in list(MM) + AGENTS:
            self.assertIn(f"`{name}`", readme, name)
        for out in list(MM.values()) + ["MONEY_MODEL_SUMMARY.md"]:
            self.assertIn(out, readme, out)

    def test_manifests_mention_the_module(self):
        for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            self.assertIn("Money Models", json.loads(read(rel))["description"], rel)
        self.assertIn("Money Models", json.loads(read(".claude-plugin/marketplace.json"))["plugins"][0]["description"])

    def test_paired_eval_exists(self):
        d = REPO / "evals" / "paired" / "mm"
        self.assertTrue((d / "prompt.md").is_file())
        self.assertTrue((d / "graders" / "criteria.md").is_file())


if __name__ == "__main__":
    unittest.main()
