# Harness 项目开发指南

本仓库用 Codex 和 Claude Code 将需求或缺陷转化为可验证的交付。业务模块可使用 Java、Go、Python 或其他语言。Harness 工具本身在 Ubuntu / WSL2 仓库根运行，使用 Python 3.9+ 标准库、Git 和 unittest。OpenSpec 管理行为规格，任务记录和验收结果使用 JSON。首次进入时阅读 [README.md](README.md)，运行 `./.codex/harness list` 选择工作流。

## 从哪里修改

| 路径 | 职责 |
| --- | --- |
| `projects/` | 业务项目的源码、原生测试与构建配置，通常按 `projects/<项目名>/` 组织 |
| `.codex/harness` | CLI 路由、任务建档、结构检查、逐项验收 |
| `.codex/commands/`、`.codex/skills/`、`.codex/agents/` | 两端共享的 OPSX 步骤、Codex 技能和智能体定义 |
| `.claude/commands/`、`.claude/skills/`、`.claude/agents/` | Claude Code 的命令入口、技能和子代理 |
| `openspec/specs/`、`openspec/changes/` | 当前行为基线、待实施或待归档的规格变更 |
| `tasks/`、`docs/templates/` | 每项任务的记录、最近一次验收及建档模板 |
| `tests/` | Harness 回归测试和可执行验收适配器 |

修改前检查工作树、目标目录指令和现有调用者，保留用户已有工作。续作先读原任务的 `task.json`、`history` 和最近的 `verification.json`。同一任务由一个写入者维护，小改动沿用原记录。[架构与职责](docs/harness-design.md)

## 需求、设计与修复

1. **确定行为。** 用具体输入、操作和可观察结果澄清规则，给已确认的场景分配稳定编号，如 `A1`。把可能改变结果的未决问题记在 `issues`。
2. **记录设计。** 改变行为时，在 `openspec/changes/<change-id>/` 写提案、规格增量和任务清单，将变更名写入任务的 `change` 字段。涉及模块边界、持久化或公共接口时，在 `design.md` 记录候选方案、选择依据、代价和重审条件。实施前运行 `openspec validate <change-id> --strict`。纯文档修改和恢复既有行为的修复可引用现行规格。
3. **实现并复测。** 从真实入口做最小改动。修复缺陷先记录复现输入、预期与实际，再复跑原失败路径及相关回归。失败时记录新观察及假设变化；缺少新证据时保存阻塞原因和首个恢复动作。
4. **交付与归档。** 按验收编号检查结果。验收通过后用 `openspec archive <change-id> --yes` 将增量合入基线，再运行 `openspec validate --all --strict`。[工程规格](openspec/specs/engineering-workflow/spec.md) · [任务协议](docs/task-record.md)

## 按模块选择编码规范和工具链

修改前先读目标模块的 README、构建清单、格式化配置和 CI。沿用模块选定的语言版本、包结构、依赖管理和测试框架。首次接入一种语言时，把可复现的构建、格式化和测试命令写在该模块的 README 中。

| 适用范围 | 编码约定 | 验证入口 |
| --- | --- | --- |
| 现有 Python Harness | 四空格缩进，函数和变量用 `snake_case`，类用 `PascalCase`，常量用 `UPPER_CASE`。按标准库、第三方库、本地模块分组导入。 | 在仓库根运行 `python3 -m unittest discover -s tests -v`，回归用例位于 `tests/test_*.py`。 |
| Java 模块 | 包名小写，类型用 `UpperCamelCase`，方法和变量用 `lowerCamelCase`。遵循模块配置的 JDK、格式化和静态检查规则。 | 根据 `pom.xml` 或 Gradle 构建文件确定工具。在构建根使用项目提供的 wrapper，例如 `./mvnw verify` 或 `./gradlew check`。 |
| Go 模块 | 按 `go.mod` 确认工具链要求，用 `gofmt` 格式化改动。测试文件用 `*_test.go`，导出标识符首字母大写。 | 在相应模块根运行 `go test ./...`；涉及多个模块时按工作区配置逐一验证。 |

修改公共接口时检查调用方、旧数据和错误路径。注释应说明兼容性、退出码等难以从代码直接看出的约束。调用外部程序使用参数列表，保留含空格、引号和中文的输入。性能改动记录可复跑的输入及前后测量结果。

## 验收与回归

在 `tests/test-project` 按“变更名 + 验收编号”登记真实测试。当前适配器调用 Harness 的 unittest。接入 Java、Go 等业务模块时，扩展适配器以在对应构建目录运行模块的原生测试，保留退出码，并记录覆盖该场景的用例。未知映射应失败。退出码 0 表示该项通过，77 表示环境不可用。跨语言接口变更应验证生产方与消费方对同一请求、响应或错误的理解一致。

以下命令在仓库根检查 Harness 结构、自测和 OpenSpec 规格：

```bash
./.codex/harness check
python3 -m unittest discover -s tests -v
openspec validate --all --strict
```

对具体任务另运行 `./.codex/harness verify <任务目录>`。以退出码 0 和本轮 `verification.json` 中的“可交付”为准。

## 提交、文档与凭据

当前主分支是 `master`。提交前检查 `git status --short --branch` 和 `git diff --cached`。提交主题说明单一目的，可使用 `docs: clarify verification steps` 等类型前缀。PR 写明关联任务、行为变化、实测命令及未验证项。修改公共入口时同步 README 示例，修改任务格式或适配器时同步任务协议。

Git 凭据位于 `/home/wanjun/data/基本信息.txt`，仅用于本地 Git 身份验证。严禁将该文件、其中内容或任何凭据副本加入提交或推送到远程仓库。日志、任务报告、测试夹具和示例一律使用占位值。发现敏感信息时先清理暂存内容。
