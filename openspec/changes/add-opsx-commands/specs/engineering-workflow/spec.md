## ADDED Requirements

### Requirement: 双客户端五阶段命令

The repository SHALL expose opsx-explorer, opsx-propose, opsx-apply, opsx-verify and opsx-archive to both clients.

#### Scenario: 从新会话发现命令

- **WHEN** 使用者在仓库根目录启动 Claude Code 或 Codex
- **THEN** 可以按名称调用五个阶段并传入需求或已有变更名。

#### Scenario: 验收失败

- **WHEN** 关联任务的真实验收仍有失败或未运行项
- **THEN** 保留活动变更并报告缺失证据，以便回到实施阶段。
