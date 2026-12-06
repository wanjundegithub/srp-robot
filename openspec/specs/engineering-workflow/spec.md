# Engineering Workflow Specification

## Purpose

约定 Codex 与 Claude Code 如何根据行为规格实施变更并提交验收证据。通过稳定的场景与验收编号，把需求、实施计划和实际运行结果连接起来，使另一工具能够继续同一项任务。

## Requirements

### Requirement: 行为变更先定义场景

The team SHALL document changed behavior in an OpenSpec delta before implementation.

#### Scenario: 新增或修改行为

- **WHEN** 任务会改变用户可观察的结果
- **THEN** 实施者先写变更提案和场景，将验收编号关联到场景，并通过严格规格校验。

### Requirement: 交付以实际验证为准

The team MUST verify each acceptance criterion before archiving a change.

#### Scenario: 场景尚未验证

- **WHEN** 有验收项尚未运行或运行失败
- **THEN** 保留变更和待办，在任务中记录恢复动作。

#### Scenario: 双入口复用同一任务

- **WHEN** 另一工具接手续作
- **THEN** 使用原任务路径，读取规格和最近的 verification.json，沿用已有验收编号。
