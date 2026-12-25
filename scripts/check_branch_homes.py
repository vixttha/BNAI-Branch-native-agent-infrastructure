"""Disposable Git fixtures for #102. No network or actual GitHub installation."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


class BranchHomes(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name)
        self.repo = self.root / "sample"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "trunk")
        (self.repo / "README.md").write_bytes(b"ordinary project\n")
        self.commit("Source only")

    def git(self, *args):
        # Ignore inherited repository bindings and personal config in these fixtures.
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        return subprocess.check_output(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
             "-c", "core.autocrlf=false", "-c", "core.hooksPath=" + str(self.root / "none"),
             *args], cwd=self.repo, env=env).decode().strip()

    def commit(self, label):
        self.git("add", "--", ".")
        self.git("commit", "-qm", label)
        return self.git("rev-parse", "HEAD")

    def default_ref(self):
        # The fixture models GitHub's default ref using the bare remote's HEAD.
        return self.git("--git-dir", str(self.root / "remote.git"), "symbolic-ref", "HEAD")

    def verify(self, binding):
        repo = str(self.root / "remote.git")

        def remote(*args):
            return self.git("--git-dir", repo, *args)

        ref = binding["ref"]
        if binding["mode"] == "default":
            if ref != self.default_ref():
                raise ValueError("default moved")
        elif ref == binding["target"] or ref == self.default_ref():
            raise ValueError("installation collision")
        if remote("rev-parse", ref) != binding["head"]:
            raise ValueError("installation moved")
        if remote("rev-parse", binding["target"]) != binding["revision"]:
            raise ValueError("target moved")
        path = binding["path"]
        if not remote("ls-tree", "--name-only", ref, "--", path):
            raise ValueError("source only")
        manifest = json.loads(remote("show", ref + ":" + path))
        if manifest != binding["expected"]:
            raise ValueError("foreign installation")
        return remote("show", ref + ":README.md")

    def exercise(self, mode):
        target = "refs/heads/trunk"
        revision = self.git("rev-parse", target)
        ref = target if mode == "default" else "refs/heads/tools/a"
        path = "agents/a/install.json" if mode == "default" else "install.json"
        expected = dict(owner="fixture", instance="A", repository=42, entry="review",
                        mode=mode, path=path, state_revision=1)
        binding = dict(mode=mode, ref=ref, head=revision, target=target, revision=revision,
                       expected=expected, path=path)
        remote = str(self.root / "remote.git")
        self.git("clone", "-q", "--bare", "--no-local", ".", remote)
        if mode == "dedicated":
            self.git("switch", "-qc", "tools/a")
            self.git("push", "-q", remote, ref)
        with self.assertRaisesRegex(ValueError, "source only"):
            self.verify(binding)
        dest = self.repo / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(expected), encoding="utf8")
        binding["head"] = self.commit("Install fixture")
        if mode == "default":
            binding["revision"] = binding["head"]
        self.git("push", "-q", remote, ref)
        self.assertEqual(self.verify(json.loads(json.dumps(binding))), "ordinary project")
        self.assertEqual(self.git("diff", "--name-only", revision, binding["head"]), path)
        with self.assertRaisesRegex(ValueError, "foreign"):
            self.verify(dict(binding, expected=dict(expected, instance="B")))
        if mode == "default":
            self.git("--git-dir", remote, "branch", "next", target)
            self.git("--git-dir", remote, "symbolic-ref", "HEAD", "refs/heads/next")
            with self.assertRaisesRegex(ValueError, "default moved"):
                self.verify(binding)
        else:
            with self.assertRaisesRegex(ValueError, "collision"):
                self.verify(dict(binding, ref=target))
            self.git("switch", "-q", "trunk")
            (self.repo / "change").touch()
            self.commit("Move target")
            self.git("push", "-q", remote, target)
            with self.assertRaisesRegex(ValueError, "target moved"):
                self.verify(binding)

    def test_dedicated(self):
        self.exercise("dedicated")

    def test_default(self):
        self.exercise("default")


if __name__ == "__main__":
    unittest.main(verbosity=2)
