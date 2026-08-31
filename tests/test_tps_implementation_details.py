"""
Tests for TPS-Implementation-Details.md

Validates the markdown file against acceptance criteria:
  AC1: Well-structured document with required sections
  AC2: Configuration steps are complete and unambiguous
  AC3: Troubleshooting section has actionable solutions
  AC4: Support Contact section has escalation details
  AC5: Document structure is consistent and well-formed
"""

import os
import re
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD_FILE = os.path.join(REPO_ROOT, "TPS-Implementation-Details.md")


def read_markdown():
    with open(MD_FILE, "r", encoding="utf-8") as f:
        return f.read()


class TestDocumentExists(unittest.TestCase):
    """The markdown file must exist in the TPS repository root."""

    def test_file_exists(self):
        self.assertTrue(
            os.path.isfile(MD_FILE),
            f"Expected {MD_FILE} to exist in the repository root",
        )

    def test_file_is_not_empty(self):
        content = read_markdown()
        self.assertGreater(len(content.strip()), 0, "Markdown file must not be empty")


class TestRequiredSections(unittest.TestCase):
    """AC1: Document must contain Introduction, Pre-requisites,
    Step-by-Step Configuration, Troubleshooting, and Support Contact sections."""

    REQUIRED_SECTIONS = [
        "Introduction",
        "Pre-requisites",
        "Step-by-Step Configuration",
        "Troubleshooting",
        "Support Contact",
    ]

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        # Extract all markdown headings (## level)
        cls.h2_headings = re.findall(r"^## (.+)$", cls.content, re.MULTILINE)

    def test_has_top_level_title(self):
        match = re.search(r"^# (.+)$", self.content, re.MULTILINE)
        self.assertIsNotNone(match, "Document must have a top-level H1 title")
        self.assertIn("TPS", match.group(1), "Title should reference TPS")

    def test_has_all_required_sections(self):
        for section in self.REQUIRED_SECTIONS:
            with self.subTest(section=section):
                self.assertIn(
                    section,
                    self.h2_headings,
                    f"Missing required section: '{section}'",
                )

    def test_has_table_of_contents(self):
        self.assertIn(
            "Table of Contents",
            self.h2_headings,
            "Document should include a Table of Contents",
        )

    def test_sections_appear_in_logical_order(self):
        section_positions = {}
        for section in self.REQUIRED_SECTIONS:
            pos = self.content.find(f"## {section}")
            self.assertNotEqual(pos, -1, f"Section '{section}' not found")
            section_positions[section] = pos

        ordered = sorted(self.REQUIRED_SECTIONS, key=lambda s: section_positions[s])
        self.assertEqual(
            ordered,
            self.REQUIRED_SECTIONS,
            "Sections must appear in the required order: "
            + " → ".join(self.REQUIRED_SECTIONS),
        )


class TestIntroductionSection(unittest.TestCase):
    """AC1 (cont.): Introduction provides an overview of TPS."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        intro_match = re.search(
            r"## Introduction\s*\n(.*?)(?=\n## )", cls.content, re.DOTALL
        )
        cls.intro = intro_match.group(1) if intro_match else ""

    def test_introduction_mentions_tps(self):
        self.assertIn("TPS", self.intro, "Introduction should mention TPS")

    def test_introduction_mentions_transaction_processing(self):
        self.assertIn(
            "Transaction Processing System",
            self.intro,
            "Introduction should explain TPS stands for Transaction Processing System",
        )

    def test_introduction_describes_purpose(self):
        purpose_keywords = ["processing", "transactional", "events"]
        found = any(kw in self.intro.lower() for kw in purpose_keywords)
        self.assertTrue(found, "Introduction should describe the purpose of TPS")

    def test_introduction_mentions_target_audience(self):
        self.assertIn(
            "developer",
            self.intro.lower(),
            "Introduction should identify developers as the target audience",
        )


class TestPrerequisitesSection(unittest.TestCase):
    """AC2 (partial): Pre-requisites lists dependencies, tools, and permissions."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        prereq_match = re.search(
            r"## Pre-requisites\s*\n(.*?)(?=\n## )", cls.content, re.DOTALL
        )
        cls.prereqs = prereq_match.group(1) if prereq_match else ""

    def test_lists_java_requirement(self):
        self.assertIn("Java", self.prereqs, "Must list Java as a required tool")

    def test_lists_maven_requirement(self):
        self.assertIn("Maven", self.prereqs, "Must list Maven as a required tool")

    def test_lists_git_requirement(self):
        self.assertIn("Git", self.prereqs, "Must list Git as a required tool")

    def test_lists_docker_requirement(self):
        self.assertIn("Docker", self.prereqs, "Must list Docker as a required tool")

    def test_specifies_minimum_versions(self):
        # Should have version numbers for tools
        version_pattern = re.compile(r"\d+(\.\d+)*")
        self.assertRegex(
            self.prereqs,
            version_pattern,
            "Pre-requisites should specify minimum version numbers",
        )

    def test_mentions_permissions(self):
        self.assertIn(
            "ermission",
            self.prereqs,
            "Pre-requisites should mention required permissions or access",
        )

    def test_has_validation_commands(self):
        validation_cmds = ["java -version", "mvn -version", "git --version", "docker --version"]
        for cmd in validation_cmds:
            with self.subTest(cmd=cmd):
                self.assertIn(
                    cmd,
                    self.prereqs,
                    f"Should include validation command: '{cmd}'",
                )

    def test_warns_against_hardcoded_credentials(self):
        self.assertIn(
            "never hardcode",
            self.prereqs.lower(),
            "Should warn against hardcoding credentials",
        )


class TestConfigurationSteps(unittest.TestCase):
    """AC2: Configuration steps are complete, ordered, and unambiguous."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        config_match = re.search(
            r"## Step-by-Step Configuration\s*\n(.*?)(?=\n## )",
            cls.content,
            re.DOTALL,
        )
        cls.config = config_match.group(1) if config_match else ""

    def test_has_numbered_steps(self):
        steps = re.findall(r"### Step \d+", self.config)
        self.assertGreaterEqual(
            len(steps), 3, "Should have at least 3 numbered steps"
        )

    def test_steps_are_sequential(self):
        step_numbers = [
            int(n) for n in re.findall(r"### Step (\d+)", self.config)
        ]
        expected = list(range(1, len(step_numbers) + 1))
        self.assertEqual(
            step_numbers, expected, "Steps must be sequentially numbered starting from 1"
        )

    def test_includes_clone_step(self):
        self.assertIn("git clone", self.config, "Must include repository clone command")

    def test_includes_env_config_step(self):
        self.assertIn(
            "Environment Variable",
            self.config,
            "Must include environment variable configuration",
        )

    def test_lists_required_env_vars(self):
        required_vars = ["TPS_ENV", "TPS_BROKER_URL", "TPS_DB_URL"]
        for var in required_vars:
            with self.subTest(var=var):
                self.assertIn(
                    var,
                    self.config,
                    f"Must document required env var: {var}",
                )

    def test_env_vars_have_descriptions(self):
        # Each required env var should have a description in the table
        for var in ["TPS_ENV", "TPS_BROKER_URL", "TPS_DB_URL"]:
            with self.subTest(var=var):
                # Look for the var in a table row with a description
                pattern = re.compile(
                    rf"\|\s*`{var}`\s*\|.*\|.*\|", re.MULTILINE
                )
                self.assertRegex(
                    self.config,
                    pattern,
                    f"Env var {var} should be documented in a table with description",
                )

    def test_includes_build_step(self):
        self.assertIn(
            "mvn", self.config, "Must include Maven build command"
        )

    def test_includes_run_step(self):
        self.assertIn(
            "spring-boot:run",
            self.config,
            "Must include command to run TPS",
        )

    def test_includes_verification_step(self):
        self.assertIn(
            "actuator/health",
            self.config,
            "Must include health check verification",
        )

    def test_includes_docker_compose(self):
        self.assertIn(
            "docker compose",
            self.config,
            "Must include docker compose for local dependencies",
        )

    def test_contains_code_blocks(self):
        code_blocks = re.findall(r"```", self.config)
        self.assertGreaterEqual(
            len(code_blocks),
            4,  # at least 2 complete code blocks
            "Configuration steps should include code examples",
        )


class TestTroubleshootingSection(unittest.TestCase):
    """AC3: Troubleshooting section has actionable solutions for common issues."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        ts_match = re.search(
            r"## Troubleshooting\s*\n(.*?)(?=\n## )", cls.content, re.DOTALL
        )
        cls.troubleshooting = ts_match.group(1) if ts_match else ""

    def test_troubleshooting_not_empty(self):
        self.assertGreater(
            len(self.troubleshooting.strip()),
            100,
            "Troubleshooting section must have substantial content",
        )

    def test_covers_missing_dependencies(self):
        self.assertIn(
            "Missing Dependenc",
            self.troubleshooting,
            "Must cover incomplete/missing dependencies scenario",
        )

    def test_covers_unsupported_environment(self):
        self.assertIn(
            "Unsupported Environment",
            self.troubleshooting,
            "Must cover unsupported environment scenario",
        )

    def test_covers_permission_errors(self):
        self.assertIn(
            "Permission",
            self.troubleshooting,
            "Must cover permission-related errors",
        )

    def test_covers_health_check_failure(self):
        self.assertIn(
            "Health Check",
            self.troubleshooting,
            "Must cover service health check failure",
        )

    def test_has_symptom_resolution_pattern(self):
        # Each issue should have Symptom + Resolution
        self.assertIn(
            "Symptom",
            self.troubleshooting,
            "Issues should describe symptoms",
        )
        self.assertIn(
            "Resolution",
            self.troubleshooting,
            "Issues should provide resolutions",
        )

    def test_resolutions_are_actionable(self):
        # Resolutions should contain numbered steps or commands
        numbered_steps = re.findall(
            r"^\d+\.\s+", self.troubleshooting, re.MULTILINE
        )
        self.assertGreaterEqual(
            len(numbered_steps),
            3,
            "Resolutions should contain numbered actionable steps",
        )

    def test_references_prerequisites_for_dependency_issues(self):
        self.assertIn(
            "Pre-requisites",
            self.troubleshooting,
            "Dependency issues should reference the Pre-requisites section",
        )


class TestSupportContactSection(unittest.TestCase):
    """AC4: Support Contact section has clear escalation instructions."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()
        support_match = re.search(
            r"## Support Contact\s*\n(.*?)(?=\n## |\Z)", cls.content, re.DOTALL
        )
        cls.support = support_match.group(1) if support_match else ""

    def test_support_section_not_empty(self):
        self.assertGreater(
            len(self.support.strip()),
            50,
            "Support Contact section must have content",
        )

    def test_has_escalation_levels(self):
        # Should define multiple escalation paths
        escalation_refs = re.findall(r"escalat", self.support, re.IGNORECASE)
        self.assertGreaterEqual(
            len(escalation_refs), 1, "Must describe escalation paths"
        )

    def test_has_chat_channel(self):
        self.assertIn(
            "tps-support",
            self.support,
            "Must provide a team chat channel for support",
        )

    def test_has_email_contact(self):
        email_pattern = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
        self.assertRegex(
            self.support, email_pattern, "Must provide an email contact"
        )

    def test_has_on_call_escalation(self):
        self.assertIn(
            "on-call",
            self.support.lower(),
            "Must mention on-call rotation for blocking issues",
        )

    def test_describes_what_to_include_when_escalating(self):
        required_info = ["command", "environment", "log"]
        for info in required_info:
            with self.subTest(info=info):
                self.assertIn(
                    info,
                    self.support.lower(),
                    f"Escalation guidance should mention including '{info}' details",
                )

    def test_references_troubleshooting_first(self):
        self.assertIn(
            "Troubleshooting",
            self.support,
            "Should direct developers to Troubleshooting before escalating",
        )


class TestDocumentConsistency(unittest.TestCase):
    """AC5: File remains well-structured and consistent."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()

    def test_uses_consistent_heading_hierarchy(self):
        # No H3 before its parent H2
        lines = self.content.split("\n")
        last_h2_seen = False
        for line in lines:
            if line.startswith("## "):
                last_h2_seen = True
            elif line.startswith("### ") and not last_h2_seen:
                self.fail("H3 heading found before any H2 heading")

    def test_no_broken_internal_links(self):
        # Find all internal markdown links like [text](#anchor)
        internal_links = re.findall(r"\[.*?\]\(#([\w-]+)\)", self.content)
        for anchor in internal_links:
            with self.subTest(anchor=anchor):
                # Heading anchors: lowercase, spaces→hyphens, strip special chars
                headings_raw = re.findall(r"^#{1,3} (.+)$", self.content, re.MULTILINE)
                anchors = [
                    re.sub(r"[^\w\s-]", "", h).strip().lower().replace(" ", "-")
                    for h in headings_raw
                ]
                self.assertIn(
                    anchor,
                    anchors,
                    f"Internal link #{anchor} does not match any heading",
                )

    def test_code_blocks_are_properly_closed(self):
        fence_count = self.content.count("```")
        self.assertEqual(
            fence_count % 2,
            0,
            "All code fences must be properly opened and closed",
        )

    def test_no_todo_or_placeholder_markers(self):
        placeholders = ["TODO", "FIXME", "XXX", "PLACEHOLDER", "TBD"]
        for marker in placeholders:
            with self.subTest(marker=marker):
                self.assertNotIn(
                    marker,
                    self.content,
                    f"Document should not contain '{marker}' markers",
                )

    def test_has_horizontal_rules_between_sections(self):
        hr_count = len(re.findall(r"^---$", self.content, re.MULTILINE))
        self.assertGreaterEqual(
            hr_count, 3, "Should use horizontal rules to separate major sections"
        )

    def test_maintenance_section_exists(self):
        self.assertIn(
            "## Maintenance",
            self.content,
            "Document should include a Maintenance section for update guidance",
        )

    def test_maintenance_preserves_structure_guidance(self):
        maint_match = re.search(
            r"## Maintenance\s*\n(.*?)(?=\n## |\Z)", self.content, re.DOTALL
        )
        maintenance = maint_match.group(1) if maint_match else ""
        self.assertIn(
            "section structure",
            maintenance.lower(),
            "Maintenance should instruct preserving the section structure",
        )


class TestEdgeCases(unittest.TestCase):
    """Edge case coverage from the feature spec."""

    @classmethod
    def setUpClass(cls):
        cls.content = read_markdown()

    def test_addresses_incomplete_dependencies(self):
        self.assertRegex(
            self.content,
            re.compile(r"missing|incomplete", re.IGNORECASE),
            "Must address incomplete/missing dependencies edge case",
        )

    def test_addresses_unsupported_environments(self):
        self.assertRegex(
            self.content,
            re.compile(r"unsupported.+environment|environment.+compat", re.IGNORECASE),
            "Must address unsupported environments edge case",
        )

    def test_addresses_permissions_issues(self):
        self.assertRegex(
            self.content,
            re.compile(r"permission.+(error|denied|issue)", re.IGNORECASE),
            "Must address permissions issues edge case",
        )

    def test_env_file_not_committed_warning(self):
        self.assertIn(
            "never commit",
            self.content.lower(),
            "Must warn that .env file should never be committed",
        )


if __name__ == "__main__":
    unittest.main()
