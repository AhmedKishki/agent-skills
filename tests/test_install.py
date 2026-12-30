"""Installation contracts in an isolated home, without any agent binaries."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
AGENTS = ("claude", "kilo", "cline")


class InstallTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="agent skills install-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.repo = self.root / "repo"
        (self.repo / "bin").mkdir(parents=True)
        shutil.copy2(ROOT / "bin/agent-skills", self.repo / "bin/agent-skills")
        self.home = self.root / "home"
        self.home.mkdir()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        for name in ("sh", "bash", "readlink", "dirname", "mkdir", "basename", "ln",
                     "mktemp", "date", "mv", "rm"):
            (self.bin / name).symlink_to(shutil.which(name))
        self.env = {**os.environ, "HOME": str(self.home), "PATH": str(self.bin),
                    "XDG_CONFIG_HOME": str(self.home / ".config")}
        for name in ("alpha", "beta"):
            directory = self.repo / "skills" / name
            directory.mkdir(parents=True)
            (directory / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Test.\n---\n")
        (self.repo / "skills/not-a-skill").mkdir()

    def install(self, **env):
        result = subprocess.run([str(self.repo / "bin/agent-skills"), "install"],
                                env={**self.env, **env}, capture_output=True,
                                text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def assert_links(self):
        for agent in AGENTS:
            directory = self.home / f".{agent}/skills"
            for name in ("alpha", "beta"):
                self.assertEqual(os.readlink(directory / name), str(self.repo / "skills" / name))
            self.assertFalse(os.path.lexists(directory / "not-a-skill"))

    def create_homes(self):
        for agent in AGENTS:
            (self.home / f".{agent}").mkdir(exist_ok=True)

    def assert_report(self, output, root, action):
        lines = [line.lower() for line in output.splitlines() if str(root).lower() in line.lower()]
        self.assertTrue(any(action in line for line in lines), output)
        if action == "synchronized":
            self.assertTrue(any("local skill link" in line for line in lines), output)

    def test_missing_homes_are_skipped_even_with_agent_binaries(self):
        for agent in AGENTS:
            binary = self.bin / agent
            binary.write_text("#!/usr/bin/env bash\nexit 99\n")
            binary.chmod(0o755)
        output = self.install()
        for root in [self.home / f".{agent}" for agent in AGENTS] + [self.home / ".config/kilo",
                                                                     self.home / ".codex"]:
            self.assertFalse(os.path.lexists(root))
            self.assert_report(output, root, "skipped")
        self.assertFalse(os.path.lexists(self.home / ".agents"))
        self.assertTrue((self.home / ".local/bin/agent-skills").is_symlink())

    def test_existing_subset_creates_skills_but_not_other_homes(self):
        root = self.home / ".cline"
        root.mkdir()
        output = self.install()
        self.assertEqual(os.readlink(root / "skills/alpha"), str(self.repo / "skills/alpha"))
        self.assert_report(output, root, "synchronized")
        for agent in ("claude", "kilo"):
            missing = self.home / f".{agent}"
            self.assertFalse(missing.exists())
            self.assert_report(output, missing, "skipped")

    def test_kilo_xdg_default_and_override(self):
        native = self.home / ".kilo"
        native.mkdir()
        default = self.home / ".config/kilo"
        default.mkdir(parents=True)
        env = self.env.copy()
        del env["XDG_CONFIG_HOME"]
        result = subprocess.run([str(self.repo / "bin/agent-skills"), "install"],
                                env=env, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((default / "skills/alpha").is_symlink())
        shutil.rmtree(default / "skills")
        override = self.root / "custom-config/kilo"
        override.mkdir(parents=True)
        output = self.install(XDG_CONFIG_HOME=str(override.parent))
        for root in (native, override):
            self.assertTrue((root / "skills/alpha").is_symlink())
            self.assert_report(output, root, "synchronized")
        self.assertFalse((default / "skills").exists())

    def test_codex_links_into_the_shared_user_skills_folder(self):
        (self.home / ".codex").mkdir()
        shared = self.home / ".agents/skills"
        (shared / "skill-creator").mkdir(parents=True)
        (shared / "skill-creator/SKILL.md").write_text("installed by another tool\n")
        output = self.install()
        for name in ("alpha", "beta"):
            self.assertEqual(os.readlink(shared / name), str(self.repo / "skills" / name))
        self.assertFalse(os.path.lexists(shared / "not-a-skill"))
        self.assertEqual((shared / "skill-creator/SKILL.md").read_text(),
                         "installed by another tool\n")
        self.assert_report(output, shared, "synchronized")
        self.assertIn("Codex", output)

    def test_codex_home_override_receives_backups(self):
        codex_home = self.root / "codex-home"
        codex_home.mkdir()
        shared = self.home / ".agents/skills"
        shared.mkdir(parents=True)
        (shared / "alpha").write_text("original file")
        output = self.install(CODEX_HOME=str(codex_home))
        self.assertEqual(os.readlink(shared / "alpha"), str(self.repo / "skills/alpha"))
        backups = list((codex_home / "skill-backups").glob("*/alpha"))
        self.assertEqual([p.read_text() for p in backups], ["original file"])
        self.assertFalse((self.home / ".codex").exists())
        self.assert_report(output, shared, "synchronized")

    def test_codex_without_home_leaves_the_shared_folder_alone(self):
        shared = self.home / ".agents/skills"
        shared.mkdir(parents=True)
        output = self.install()
        self.assertEqual(list(shared.iterdir()), [])
        self.assertFalse((self.home / ".codex").exists())
        self.assert_report(output, self.home / ".codex", "skipped")

    def test_symlink_directory_root_works_and_invalid_roots_are_untouched(self):
        target = self.root / "agent-home"
        target.mkdir()
        (self.home / ".claude").symlink_to(target, target_is_directory=True)
        (self.home / ".kilo").write_text("keep root file")
        (self.home / ".cline").symlink_to(self.root / "missing")
        output = self.install()
        self.assertTrue((target / "skills/alpha").is_symlink())
        self.assertEqual((self.home / ".kilo").read_text(), "keep root file")
        self.assertEqual(os.readlink(self.home / ".cline"), str(self.root / "missing"))
        self.assertFalse((self.root / "missing").exists())
        for agent in ("kilo", "cline"):
            self.assert_report(output, self.home / f".{agent}", "skipped")

    def test_install_without_agents_is_idempotent_and_warns_about_path(self):
        self.create_homes()
        sentinels = {}
        for relative in (".bashrc", ".profile", ".zshrc", ".config/kilo/kilo.jsonc",
                         ".claude/settings.json", ".cline/settings.json"):
            path = self.home / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("unchanged sentinel\n")
            sentinels[path] = path.read_bytes()
        before = {p.relative_to(self.home) for p in self.home.rglob("*") if p.is_file()}
        output = self.install()
        self.assertIn("PATH", output)
        self.assertIn(str(self.home / ".local/bin"), output)
        self.assert_links()
        for agent in AGENTS:
            self.assert_report(output, self.home / f".{agent}", "synchronized")
        command = self.home / ".local/bin/agent-skills"
        self.assertEqual(command.resolve(), self.repo / "bin/agent-skills")
        output = self.install(PATH=f"{self.home / '.local/bin'}:{self.bin}")
        self.assertNotIn("PATH", output)
        self.assert_links()
        for agent in AGENTS:
            self.assert_report(output, self.home / f".{agent}", "synchronized")
        self.assertFalse(any(self.home.glob(".*/skill-backups/*")))
        for path, content in sentinels.items():
            self.assertEqual(path.read_bytes(), content)
        after = {p.relative_to(self.home) for p in self.home.rglob("*")
                 if p.is_file() and not p.is_symlink()}
        self.assertEqual(after, before)

    def test_installed_command_discovers_additions_and_exposes_edits(self):
        self.create_homes()
        self.install()
        added = self.repo / "skills/new-skill"
        added.mkdir()
        (added / "SKILL.md").write_text("new instructions\n")
        (self.repo / "skills/alpha/SKILL.md").write_text("updated instructions\n")
        result = subprocess.run(
            [str(self.home / ".local/bin/agent-skills"), "install"],
            env=self.env, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for agent in AGENTS:
            directory = self.home / f".{agent}/skills"
            self.assertEqual(os.readlink(directory / "new-skill"), str(added))
            self.assertEqual((directory / "alpha/SKILL.md").read_text(), "updated instructions\n")

    def test_conflicts_are_preserved_in_unique_backup_directories(self):
        # Freeze date so repeated runs cannot rely on second-resolution names.
        (self.bin / "date").unlink()
        date = self.bin / "date"
        date.write_text("#!/usr/bin/env bash\nprintf '20261024T120000\\n'\n")
        date.chmod(0o755)
        for iteration, kind in enumerate(("file", "directory", "link", "broken")):
            for agent in AGENTS:
                directory = self.home / f".{agent}/skills"
                directory.mkdir(parents=True, exist_ok=True)
                conflict = directory / "alpha"
                if conflict.is_symlink():
                    conflict.unlink()
                if kind == "file":
                    conflict.write_text("original file")
                elif kind == "directory":
                    conflict.mkdir()
                    (conflict / "payload").write_text("original directory")
                else:
                    target = self.root / ("existing" if kind == "link" else "missing")
                    if kind == "link":
                        target.mkdir(exist_ok=True)
                    conflict.symlink_to(target)
            self.install()
            self.assert_links()
            for agent in AGENTS:
                backups = list((self.home / f".{agent}/skill-backups").glob("*/alpha"))
                self.assertEqual(len(backups), iteration + 1)
                self.assertEqual(sum(p.is_symlink() for p in backups), max(0, iteration - 1))
                self.assertTrue(any(not p.is_symlink() and p.is_file()
                                    and p.read_text() == "original file" for p in backups))
                if iteration >= 1:
                    self.assertTrue(any(p.is_dir() and (p / "payload").is_file()
                                        and (p / "payload").read_text() == "original directory"
                                        for p in backups))
                for previous in ("existing", "missing")[:max(0, iteration - 1)]:
                    self.assertTrue(any(p.is_symlink() and os.readlink(p) == str(self.root / previous)
                                        for p in backups))

    def test_links_of_a_moved_checkout_are_replaced_without_backup(self):
        self.create_homes()
        self.install()
        moved = self.root / "moved"
        self.repo.rename(moved)
        self.repo = moved
        self.install()
        self.assert_links()
        self.assertFalse(any(self.home.glob(".*/skill-backups/*")))
        self.assertEqual(os.readlink(self.home / ".local/bin/agent-skills"),
                         str(moved / "bin/agent-skills"))

    def test_foreign_command_is_left_alone(self):
        command = self.home / ".local/bin/agent-skills"
        command.parent.mkdir(parents=True)
        command.write_text("another program")
        self.assertIn("left alone", self.install())
        self.assertEqual(command.read_text(), "another program")

    def test_stale_cleanup_preserves_unrelated_entries(self):
        self.create_homes()
        self.install()
        (self.repo / "skills/alpha/SKILL.md").unlink()
        shutil.rmtree(self.repo / "skills/beta")
        for agent in AGENTS:
            directory = self.home / f".{agent}/skills"
            (directory / "personal").mkdir()
            (directory / "personal/note").write_text("keep")
            (directory / "file").write_text("keep file")
            (directory / "foreign").symlink_to(self.root / "missing")
            (directory / "nested").symlink_to(self.repo / "skills/alpha/missing")
            (directory / "alias").symlink_to(self.repo / "skills/alpha")
        self.install()
        for agent in AGENTS:
            directory = self.home / f".{agent}/skills"
            for name in ("alpha", "beta"):
                self.assertFalse(os.path.lexists(directory / name))
            self.assertEqual((directory / "personal/note").read_text(), "keep")
            self.assertEqual((directory / "file").read_text(), "keep file")
            for name, target in (("foreign", self.root / "missing"),
                                 ("nested", self.repo / "skills/alpha/missing"),
                                 ("alias", self.repo / "skills/alpha")):
                self.assertEqual(os.readlink(directory / name), str(target))
