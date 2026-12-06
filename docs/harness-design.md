# Harness 的职责

| 工程问题 | 承载方式 | 入口或文件 | 验证方式 |
| --- | --- | --- | --- |
| 新会话如何定位目标、入口和约束 | 导航与只读仓库调查 | AGENTS.md、discover → repo-discovery | 输出可打开的路径、观察事实、待验证假设 |
| 一句话如何变成验收条件 | 需求澄清与唯一任务记录 | requirement-analysis、docs/templates/task.json | 每项有独立编号、输入与可观察结果 |
| 如何做设计与执行规划 | 在同一设计中记录选项、影响、顺序、依赖及每步完成条件 | solution-design | 从每个编号追到改动位置与验证途径 |
| 怎样实现并验证需求 | 增量实施 skill 与机械验证命令 | requirement-loop、verify | 每轮留下实际实验；最终逐项检查 |
| 怎样修复缺陷、停止空转 | 以复现、区分性实验及回归驱动修复 | bug-loop | 比对原失败路径前后结果与相关回归 |
| 怎样审查已有变更 | 基于工作树与实际补丁做独立审查 | review → change-review | 位置、证据、影响与复核结果 |
| 中断后怎样接手 | 两个循环持续写同一记录，恢复时对照工作树 | resume → task-resume、tasks/ | 指出有证据支持的首个动作 |
| 如何发现误报与重复错误 | 自动结构检查、验收门禁、针对重复失败的维护 | check、verify、maintain → harness-maintenance | 在原失败夹具上证明改进前后差异 |

业务栈、架构边界、权限模型、依赖与部署目标等待首个实际需求确定。设计时先追踪现有调用链，有实际取舍再记录决定。

Codex 的命令入口位于 `.codex/harness`。Claude Code 读取根目录 CLAUDE.md，并从 `.claude/skills/` 加载共享工作流。两端采用同一套任务和 [OpenSpec 规格](../openspec/specs/engineering-workflow/spec.md)。
