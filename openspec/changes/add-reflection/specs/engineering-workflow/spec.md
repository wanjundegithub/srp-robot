## ADDED Requirements

### Requirement: 独立反思

The workflow SHALL review both planning and execution artifacts in a separate read-only agent context.

#### Scenario: 计划缺少边界场景

- **WHEN** 计划遗漏与目标有关的可复现边界条件
- **THEN** 审查者列出对应验收项、依据和修改请求，作者修改后重新送审。

#### Scenario: 实现可以进入验收

- **WHEN** 独立审查确认实现和测试覆盖规格，且已有发现已解决
- **THEN** 主智能体记录批准结论并进入业务验收。

#### Scenario: 证据不足

- **WHEN** 缺少必要产物、运行证据或独立审查环境
- **THEN** 主智能体记录缺口及恢复动作，保留当前阶段。
