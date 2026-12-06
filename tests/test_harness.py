import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class HarnessTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "带 空格"
        for name in (".codex", ".claude", "docs", "openspec", "tests"):
            shutil.copytree(ROOT / name, self.root / name, symlinks=True)
        for name in ("AGENTS.md", "CLAUDE.md", "README.md"):
            shutil.copy(ROOT / name, self.root)
        (self.root / "tasks").mkdir()
        self.tools = self.root / "tools"
        self.tools.mkdir()
        for tool in ("python3", "git"):
            (self.tools / tool).symlink_to(shutil.which(tool))
        self.stub = self.tools / "codex"
        self.stub.write_text('#!/usr/bin/env python3\nimport sys,json,os\nfrom pathlib import Path\n'
                             'Path("capture").write_text(json.dumps([sys.argv[1:],sys.stdin.read()]))\n'
                             'sys.exit(int(os.environ.get("STUB_RC", 0)))\n')
        self.stub.chmod(0o755)
        subprocess.run(["git", "init", "-q", self.root], check=True)

    def cli(self, *args, code=0, **env):
        p = subprocess.run([self.root / ".codex/harness", *args], cwd=self.root,
                           capture_output=True, text=True, stdin=subprocess.DEVNULL,
                           env=dict(os.environ, PATH=str(self.tools), **env))
        self.assertEqual(p.returncode, code, (p.stdout, p.stderr))
        return p.stdout + p.stderr

    def new(self):
        return self.root / self.cli("new", "订单").strip()

    def test_commands(self):
        self.assertIn("用法", self.cli("--help"))
        self.assertIn("task-resume", self.cli("list"))
        self.assertIn("未知命令", self.cli("oops", code=2))
        self.assertIn("需要", self.cli("bug-loop", code=2))
        self.cli("install-skills")
        self.assertFalse((self.root / ".agents").exists())
        self.assertIn("项目技能目录", self.cli("doctor"))
        self.assertIn("退出 23", self.cli("discover", "入口", code=23, STUB_RC="23"))
        self.stub.unlink()
        self.assertIn("不可用", self.cli("bug-loop", "报错", code=127))
        self.assertIn("不可用", self.cli("doctor", code=1))

    def test_routes_and_literal_inputs(self):
        value = """订单 ' " $(touch INJECTED) ; touch INJECTED | & `touch INJECTED`"""
        task = self.new().rename(self.root / "tasks/任 务")
        routes = {"discover": "repo-discovery", "review": "change-review",
                  "resume": "task-resume", "maintain": "harness-maintenance"}
        for name in ("requirement-analysis", "solution-design", "requirement-loop", "bug-loop"):
            routes[name] = name
        for cmd, skill in routes.items():
            val = str(task.relative_to(self.root)) if cmd in ("review", "resume", "solution-design") else value
            self.cli(cmd, val)
            args, prompt = json.loads((self.root / "capture").read_text())
            self.assertEqual(args, ["exec"] + (["-s", "read-only"] if cmd in ("discover", "review") else []) + ["-"])
            self.assertEqual(prompt.splitlines()[0], "$" + skill)
            data = json.loads(prompt.splitlines()[-1])
            self.assertEqual(data["input"], val)
            if val != value:
                self.assertEqual(data["task"], val)
            self.assertFalse((self.root / "INJECTED").exists())

    def test_openspec_delivery_gate(self):
        task = self.new()
        record = task / "task.json"
        data = json.loads(record.read_text())
        data.update(change="add-filter", state="ready",
                    acceptance=[dict(id="A1", expect="显示过滤结果", done=True)])
        record.write_text(json.dumps(data))
        self.cli("verify", task, code=2)
        report = task / "verification.json"
        self.assertIn("找不到 OpenSpec", json.loads(report.read_text())["error"])
        change = self.root / "openspec/changes/add-filter"
        change.mkdir()
        runner = self.root / "tests/test-project"
        runner.write_text("#!/bin/sh\nexit 0\n")
        runner.chmod(0o755)
        validator = self.tools / "openspec"
        validator.write_text('#!/bin/sh\nexit "${SPEC_RC:-0}"\n')
        validator.chmod(0o755)
        self.cli("verify", task, code=2, SPEC_RC="1")
        self.assertEqual(json.loads(report.read_text())["checks"], [])
        self.cli("verify", task)
        self.assertEqual(json.loads(report.read_text())["openspec"]["argv"],
                         ["openspec", "validate", "add-filter", "--type", "change", "--strict"])
        archive = change.parent / "archive"
        archive.mkdir(exist_ok=True)
        change.rename(archive / "2026-12-06-add-filter")
        self.cli("verify", task)
        self.assertIn("--specs", json.loads(report.read_text())["openspec"]["argv"])

    def test_unmapped_criterion(self):
        task = self.new()
        record = task / "task.json"
        data = json.loads(record.read_text())
        runner = self.root / "tests/test-project"
        for change, criterion in [("other-change", "A1"), ("link-examples-to-tests", "A999")]:
            with self.subTest(change=change, criterion=criterion):
                data["change"] = change
                record.write_text(json.dumps(data))
                result = subprocess.run([runner, task, criterion], capture_output=True, text=True)
                self.assertEqual(result.returncode, 1)
                self.assertIn("未登记验收测试", result.stderr)

    def test_evidence_and_continuity(self):
        t, other = self.new(), self.new()
        before = (other / "task.json").read_bytes()
        record = t / "task.json"
        r = json.loads(record.read_text())
        r.update(state="ready", acceptance=[dict(id="A1", expect="原路径刷新", done=True),
                                            dict(id="A2", expect="回归通过", done=False)])
        record.write_text(json.dumps(r))
        (self.root / "tests/test-project").unlink()
        self.assertIn("业务验证未配置", self.cli("verify", t, code=1))
        def report():
            return json.loads((t / "verification.json").read_text())
        self.assertEqual(report()["checks"][0]["result"], "未运行")
        runner = self.root / "tests/test-project"
        runner.write_text('#!/bin/sh\n[ "$2" = A1 ] || exit "${TEST_RC:-0}"\n')
        runner.chmod(0o755)
        self.cli("verify", t, code=77, TEST_RC="77")
        self.assertEqual(report()["checks"][1]["result"], "环境不可用")
        r["acceptance"][1]["done"] = True
        record.write_text(json.dumps(r))
        self.cli("verify", t, code=8, TEST_RC="8")
        self.assertEqual((report()["passed"], report()["pending"]), (1, ["A2"]))
        self.cli("resume", t)
        self.assertEqual(report()["checks"][1]["exit"], 8)
        r["acceptance"][1]["done"] = False
        record.write_text(json.dumps(r))
        self.cli("verify", t, code=1)
        self.assertIn("未达到", report()["result"])
        r["acceptance"][1]["done"] = True
        record.write_text(json.dumps(r))
        self.cli("verify", t)
        self.assertEqual(report()["result"], "可交付")
        self.assertEqual((other / "task.json").read_bytes(), before)
        (self.root / ".codex/skills/bug-loop/SKILL.md").unlink()
        self.cli("verify", t, code=2)
        self.assertEqual(report()["result"], "检查失败")
