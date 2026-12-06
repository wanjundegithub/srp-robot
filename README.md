# Codex 与 Claude Code 工程 Harness

在 Ubuntu / WSL2 仓库根运行。需要 Python 3.9+、Git。模型工作流使用已配置的 Codex CLI 或 Claude Code。第一条命令可运行 `./.codex/harness --help`。运行 `./.codex/harness doctor` 查看本地状态。Codex CLI 0.174.0 可直接发现仓库中的技能。

- `.codex/agents/` 保存智能体配置，例如只读审查者 reflector。
- `.codex/skills/` 保存 Codex 可发现的技能和 OPSX 调用入口。
- `.codex/commands/` 保存六个 OPSX 命令的完整步骤，供 Codex 和 Claude Code 共同读取。

只读调查可运行 `./.codex/harness discover "定位业务验证入口"`。

## 项目代码放在哪里

`projects/` 存放业务项目代码。每个项目可使用自己的子目录，例如 `projects/order-service/`，其中存放源码、原生测试和构建配置。开发时进入相应项目的构建目录，按项目 README 运行测试。回到 Harness 根目录运行 `./.codex/harness verify <任务目录>`，按验收编号核对结果。

## Claude Code 与 OpenSpec

在仓库根启动 `claude`，用 `/requirement-analysis 用户希望按状态筛选订单` 开始分析。后续用 `/solution-design <任务路径>` 和 `/requirement-loop <任务路径>` 推进。Claude Code 从 `.claude/skills/` 直接发现项目技能。Claude Code 的 OPSX 入口位于 `.claude/commands/`。

行为变更使用 OpenSpec CLI（本仓库使用 2.3.0 验证）。先写提案和规格场景，严格校验后实施，验收通过后归档。步骤见 [任务协议](docs/task-record.md)。

在新会话中依次调用以下阶段。探索和提案接受需求描述，后续步骤沿用同一个变更名。

| 阶段 | Claude Code | Codex |
| --- | --- | --- |
| 探索 | `/opsx-explorer` | `$opsx-explorer` |
| 提案 | `/opsx-propose` | `$opsx-propose` |
| 独立反思 | `/opsx-reflect plan <变更名>` | `$opsx-reflect plan <变更名>` |
| 实施 | `/opsx-apply` | `$opsx-apply` |
| 验收 | `/opsx-verify` | `$opsx-verify` |
| 归档 | `/opsx-archive` | `$opsx-archive` |

提案完成时调用 plan 反思，实施完成时用 execution 反思检查代码和测试。批准后分别进入实施与验收，退回时由原作者修正并复审。具体判定见[反思审查协议](docs/reflection.md)。

## 从一句需求到交付

```bash
T=$(./.codex/harness new "用户希望按状态筛选订单")
./.codex/harness requirement-analysis "$T"
./.codex/harness solution-design "$T"
./.codex/harness requirement-loop "$T"
./.codex/harness review "$T"
./.codex/harness verify "$T"
```

分析产生带编号的可测条件，设计在同一 task.json 关联改动与验证，开发循环留下实现、测试和每轮结果。review 输出带位置的发现，按发现修正并复核。verify 退出 0 且本轮 verification.json 写明“可交付”表示通过。也可直接用 `./.codex/harness requirement-loop "用户希望按状态筛选订单"` 建档实施。

## 从报错到修复

```bash
T=$(./.codex/harness new "清空筛选条件后结果没有刷新")
./.codex/harness bug-loop "$T"
./.codex/harness verify "$T"
```

在 history 核对原失败输入、区分根因的实验、修复后的复跑与回归结果。没有业务代码或无法复现时，任务应留下具体缺口和下一步。直接把报错传给 bug-loop 也会先打印新任务路径。

## 从已有任务恢复

```bash
ls -d tasks/*/
read -r -p '粘贴任务目录：' T
./.codex/harness resume "$T"
./.codex/harness requirement-loop "$T"   # 缺陷任务改用 bug-loop
./.codex/harness verify "$T"
```

恢复答复应引用当前文件和最近验证，指出第一项可执行动作。沿用原路径可保留历史。核对任务类型后继续；最终状态以最新验证为准。

## 本地检查

```bash
./.codex/harness check
python3 -m unittest discover -s tests -v
```

check 验证 Harness 结构，自测在临时工作区执行。业务测试由 tests/test-project 接入，已登记的验收编号会运行对应的真实测试，新增场景时在适配器中扩展映射。查看 [任务字段与适配器约定](docs/task-record.md)、[设计表](docs/harness-design.md) 和 [本次验收记录](docs/validation.md)。
