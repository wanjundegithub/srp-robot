# opsx-reflect

接受 `plan <变更名>` 或 `execution <变更名>`。定位关联的 tasks/*/task.json 与 openspec/changes/<变更名>/。将阶段、任务路径、变更路径、相关文件和测试证据交给一个新建的 reflector 子智能体。在 Codex 选择同名 agent，在 Claude Code 使用 Agent 工具的 reflector 类型。传递原始产物位置，让审查者按 docs/reflection.md 自行核对。

等待独立答复，由主智能体将阶段、审查范围、结论、依据、待办写入原任务的 history 和 next。revise 时由 planner 或 executor 修改自己的产物，再以新上下文复审。blocked 时补齐所列证据。approve 后 plan 可进入实施，execution 可进入 verify。只有新任务或实质改动才需要重新审查相应阶段。若无法启动独立智能体或定位唯一任务，报告阻塞和恢复动作。
