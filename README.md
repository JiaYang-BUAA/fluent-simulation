# Fluent 仿真与验证 · fluent-simulation

A Chinese-language Codex skill for planning, running and checking Ansys Fluent simulations.

从几何和工况表制定计算方案，执行与诊断 Fluent 批量计算，或从已有 case/data 评估改型收益及其可信度。

| 从哪里开始 | 能得到什么 |
|---|---|
| [开算方案与估时](references/preflight.md) | 确认初始条件和边界，选择物理模型，给出三档网格、资源与墙钟耗时的估算依据。 |
| [运行、调度与恢复](references/execution.md) | 安排并行工况，处理监控过期、资源冲突及单例失败，跟踪至整批收尾。 |
| [异常场与算例可比性](references/diagnostics.md) | 定位限幅和界面误差，核查跨网格、跨求解后端的结果能否参与排名。 |
| [传热专项验收](references/thermal-validation.md) | 逐区核对热源，对比仪器测点和真实场热点，检查回流、分流与脉冲响应。 |
| [局部模型与整机验证](references/local-modeling.md) | 复算局部原型，评估截断边界的影响，筛选值得整机复核的改型。 |
| [设计优化与搜索充分性](references/design-optimization.md) | 根据改型假设和剩余预算决定下一轮，分开评价结构收益、控制收益和排名稳定性。 |
| [指标自测与可复算交付](references/reproducibility.md) | 在基准场验证指标提取脚本，交付可复核的结果与文件清单。 |

## 安装与使用

把本仓库放到 Codex 的个人技能目录，文件布局应为 `skills/fluent-simulation/SKILL.md`。例如在 PowerShell 中：

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
git clone https://github.com/JiaYang-BUAA/fluent-simulation.git (Join-Path $root 'skills/fluent-simulation')
```

若同名技能已存在，请先比较内容。安装后在新任务中使用：

> 用 $fluent-simulation 检查这个换热芯的 STEP 和工况表，先别开算。推荐模型，比较三档网格、资源和预计时间。

> 用 $fluent-simulation 审阅已有粗细网格结果，分别判断换热量、热侧压降和最高壁温的变化能否分辨。

> 用 $fluent-simulation 比较这几版冷板。先核查每组芯片的温限和最小裕量，再按给定评分公式给合格方案排序。

> 用 $fluent-simulation 复核这组局部改型。切面给定温度与给定热流时，预测收益差得很大。根据已有记录判断哪些候选值得做整机验证。

规划和离线审阅可使用已有材料。真实求解需要 Fluent、许可证和兼容的 PyFluent、MCP 或 Journal 执行途径。可选的[文件清单工具](scripts/bundle_manifest.py)使用 Python 3.9+ 标准库。仓库中的算例数据用于教学。

技能入口：[SKILL.md](SKILL.md)。工作流组织参考 [cavoiie/fluent-cfd-skill](https://github.com/cavoiie/fluent-cfd-skill)，执行接口参考 [Ansys 官方 PyFluent MCP](https://github.com/ansys/pyfluent-mcp)。本项目为独立社区技能。

在基准上自测指标提取方法的做法参考 [AI-CFD-Scientist](https://github.com/csml-rpi/AI-CFD-Scientist/blob/main/cfd-skills/cfd-pipeline/SKILL.md)，交付清单设计参考 [NVlabs FAIR Simulation Packager](https://github.com/NVlabs/Skill2Env/blob/main/SkillHub/skills/fair-simulation-packager/SKILL.md)。
