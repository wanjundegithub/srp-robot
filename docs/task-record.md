# 一份记录随任务推进

命令接受一个完整的 UTF-8 参数。已有任务传 tasks/ 下的直接子目录或其中的 task.json；从仓库外调用时也可传绝对路径。新描述会创建独立目录并先打印路径。用 .codex/harness new 单独建档。相同描述可以对应不同真实任务，续作请传路径。一次只由一个写入者推进同一个任务。

task.json 是可编辑的事实记录。goal 为目标，state 取 open、blocked 或 ready（申请验收），acceptance 每项形如 `{"id":"A1","expect":"清空后列表重新显示全部订单","done":false}`。编号稳定，done 表示已有针对性证据。files 列已有相关文件的仓库相对路径。design、history、issues 为字符串数组，next 写首个可执行动作。每次暂停前存下未解决问题、最近实际命令、退出码和下一步。阻塞时写明所需条件。修复拼写等小任务可只维护一项验收、一条历史。

tests/test-project 已接入 Harness 自身的验收测试，业务项目可在此扩展测试映射，接口是两个独立参数：任务目录的仓库相对路径、单个验收编号。从仓库根运行。适配器按 (change, 验收编号) 查找具体 unittest 方法，把已知场景映射到真实测试，未知编号应失败；0 表示覆盖该项且通过，77 表示环境不可用，其余退出码表示失败。人工检查应在 history 记录操作、实际观察与局限，不能用空适配器代替证据。

verify 先检查 Harness 结构，再读取记录、逐项调用适配器，原子替换同目录 verification.json，包含命令、时间、退出码、覆盖编号和未验证项。ready、所有 done、无 issues 且本轮检查全部通过才可交付。修改实现、验收项或测试后重新运行。旧报告仅代表当次现场。未配置测试时记录未运行。Harness 自测单独使用 python3 -m unittest discover -s tests。

## 行为变更与 OpenSpec

1. 从 `openspec/specs/<能力>/spec.md` 确认当前行为。用 `openspec new change add-order-filter` 建立变更，把 `"change": "add-order-filter"` 写入原 task.json。
2. 在变更目录写 proposal.md、design.md、tasks.md 和 `specs/<能力>/spec.md`。增量用 `## ADDED Requirements`、`## MODIFIED Requirements` 或 `## REMOVED Requirements`。新增和修改的要求各含可观察的 WHEN/THEN 场景，例如清空筛选后恢复全部订单。
3. 在 task.json 的 design 写明如“ A1 → 清空筛选场景 → 订单列表回归测试”。实施前运行 `openspec validate add-order-filter --strict`，再按 tasks.md 的清单逐项实施和复测。
4. 运行 `./.codex/harness verify <任务路径>`。有关联变更时，它先校验规格，再运行原有验收适配器。通过后执行 `openspec archive add-order-filter --yes` 并复核 `openspec validate --all --strict`。归档后保留原 change ID，复验时检查现行基线。
