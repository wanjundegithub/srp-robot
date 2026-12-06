## ADDED Requirements

### Requirement: 从实例到断言

The team SHALL map each agreed example to an acceptance criterion and an executable check. The adapter MUST fail for an unmapped criterion.

#### Scenario: A1 已完成标记但验收失败

- **WHEN** A1 已标记完成而本轮测试失败，或测试通过但仍有验收项待确认
- **THEN** verify 返回非零，并在 verification.json 列出未满足的编号。

#### Scenario: A2 其他变更重用 A1

- **WHEN** 未登记的变更也使用 A1，或已登记的变更请求未知编号
- **THEN** 适配器返回非零，不能借用其他场景的测试结果。

### Requirement: 关键架构决策可复核

The designer SHALL document the alternatives, rationale, costs and revisit conditions for changes to module boundaries, persistence or public interfaces.

#### Scenario: 选择验收路由

- **WHEN** 设计者选择让适配器按变更和验收编号选择测试
- **THEN** 在 design.md 说明编号作用域、维护成本以及何时应改用其他路由。
