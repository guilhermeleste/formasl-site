#!/usr/bin/env python3
"""Check that production is open to agents and local previews are not."""
import tempfile
import unittest
from pathlib import Path
from urllib.robotparser import RobotFileParser

from build import add_cf_files


class AgentPolicyTests(unittest.TestCase):
    def robots(self, origin):
        with tempfile.TemporaryDirectory(prefix="forma-agent-policy-") as directory:
            root = Path(directory)
            add_cf_files(root, origin)
            return (root / "robots.txt").read_text()

    def test_production_allows_every_agent(self):
        text = self.robots("https://formasl.org")
        self.assertIn("Sitemap: https://formasl.org/sitemap.xml\n", text)
        parser = RobotFileParser()
        parser.parse(text.splitlines())
        for agent in ("Forma-Agent-Test/1.0", "Claude-User", "ClaudeBot", "GPTBot", "CCBot"):
            for path in ("/pt/", "/en/", "/en/formasl"):
                with self.subTest(agent=agent, path=path):
                    self.assertTrue(parser.can_fetch(agent, path))

    def test_local_preview_remains_disallowed(self):
        parser = RobotFileParser()
        parser.parse(self.robots(None).splitlines())
        self.assertFalse(parser.can_fetch("Forma-Agent-Test/1.0", "/pt/"))


if __name__ == "__main__":
    unittest.main()
