# opsx-apply

实施开始前核对当前计划最近一次 plan 审查；缺失或计划发生实质变化时先执行 opsx-reflect plan <变更名>。仅在批准后实施。

读取变更关联的 task.json、规格、设计及未完成清单。用 openspec validate <id> --strict 检查规格，再读取 openspec instructions apply --change <id> --json。逐项实施，运行真实测试，记录验收编号、命令与结果，完成一项勾选一项；需求改变时先修订规格。完成后执行 opsx-reflect execution <变更名>，返工项交还执行者；批准后交给 opsx-verify。

为每个已确认实例选择能观察其结果的断言，并在 tests/test-project 登记对应测试。有分层约束时，将规定的依赖方向写成可运行的架构检查。记录哪种错误实现会触发断言。
