# Codex 工程 Harness

在 Ubuntu / WSL2 仓库根运行。需要 Python 3.9+、Git 与已配置的 Codex CLI。第一条命令可运行 `./bin/harness --help`。运行 `./bin/harness doctor` 查看本地状态。若首次落地时 .git 与 .agents 被只读挂载，请在挂载解除后的项目目录运行以下命令；已有 Git 仓库或位于父仓库时跳过 git init。

```bash
git init
./bin/harness install-skills
./bin/harness doctor
./bin/harness list
```

install-skills 将 .agents/skills/ 下的相对链接指向 skills/，允许新 Codex 会话发现工作流。可将这些链接随仓库纳入版本管理。命令通过 codex exec 的标准输入显式传入 $skill-name、SKILL.md 路径及 JSON 数据。未安装链接时命令仍能引用源文件。模型执行使用本机配置；doctor 不联系模型服务。只读调查可运行 `./bin/harness discover "定位业务验证入口"`。

## 从一句需求到交付

```bash
T=$(./bin/harness new "用户希望按状态筛选订单")
./bin/harness requirement-analysis "$T"
./bin/harness solution-design "$T"
./bin/harness requirement-loop "$T"
./bin/harness review "$T"
./bin/harness verify "$T"
```

分析产生带编号的可测条件，设计在同一 task.json 关联改动与验证，开发循环留下实现、测试和每轮结果。review 输出带位置的发现，按发现修正并复核。verify 退出 0 且本轮 verification.json 写明“可交付”表示通过。也可直接用 `./bin/harness requirement-loop "用户希望按状态筛选订单"` 建档实施。

## 从报错到修复

```bash
T=$(./bin/harness new "清空筛选条件后结果没有刷新")
./bin/harness bug-loop "$T"
./bin/harness verify "$T"
```

在 history 核对原失败输入、区分根因的实验、修复后的复跑与回归结果。没有业务代码或无法复现时，任务应留下具体缺口和下一步。直接把报错传给 bug-loop 也会先打印新任务路径。

## 从已有任务恢复

```bash
ls -d tasks/*/
read -r -p '粘贴任务目录：' T
./bin/harness resume "$T"
./bin/harness requirement-loop "$T"   # 缺陷任务改用 bug-loop
./bin/harness verify "$T"
```

恢复答复应引用当前文件和最近验证，指出第一项可执行动作。沿用原路径可保留历史。核对任务类型后继续；最终状态以最新验证为准。

## 本地检查

```bash
./bin/harness check
python3 -m unittest discover -s tests -v
```

check 验证 Harness 结构，自测在临时工作区执行。业务测试由 bin/test-project 接入，初始仓库尚无适配器。查看 [任务字段与适配器约定](docs/task-record.md)、[设计表](docs/harness-design.md) 和 [本次验收记录](docs/validation.md)。
