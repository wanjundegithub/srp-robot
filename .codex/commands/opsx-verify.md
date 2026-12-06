# opsx-verify

验收前核对当前实现的 execution 审查；缺失或实现发生实质变化时，先执行 opsx-reflect execution <变更名>。批准后继续验收。

按输入的变更名找到 change 匹配的 tasks/*/task.json。核对每个场景的实现和回归覆盖，检查 tasks.md 的完成情况，运行 openspec validate <id> --strict 和 ./.codex/harness verify <任务路径>。报告结果与 verification.json 中的未验证项。若适配器缺失或验收失败，保留变更，列出返回 opsx-apply 的具体工作。

逐项核对实例、验收编号、具体测试方法与关键断言，确认本轮命令实际覆盖对应规则。缺少映射的编号保留为未通过。
