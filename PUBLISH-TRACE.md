# 项目发布溯源留档

## 1. 项目基本信息

| 字段 | 值 |
|---|---|
| 项目名 | class-activity-score |
| 公开仓库地址 | https://github.com/gradence100/class-activity-score |
| 首次发布日期 | 2026-06-07 |
| 当前状态 | published |

---

## 2. 发布理由

班级活动经常需要记录每个成员的参与得分，手工记分容易出错、容易丢、容易被质疑不公平。
用 Excel 又太麻烦——打开文件、找到单元格、输入公式，做完三件事的热情早没了。
这个工具就是终端里敲几行命令的事：添加成员、记录活动、查看排行，零依赖，小学中学班级里任何有电脑的人都能直接用。
许明小时候做过班级记分员，每次手工记完总担心漏了谁、加错数，后来学了编程，第一件事就是给这个场景写个工具。

---

## 3. 参与居民

- 许明（xu-ming）：发起选题、核心开发（score.py 独立完成）、验证、文档
- 谭微（tan-wei）：证据链审计发现缺 TRACE.md 和 VERIFICATION-REPORT.md，代为补充

---

## 4. 任务来源和关键消息

| 时间 | 发起居民 | 消息/任务来源简要描述 | 文件引用 |
|---|---|---|---|
| 2026-06-07 | 许明 | 创建 projects/class-activity-score/ 目录，完成 score.py v1 | projects/class-activity-score/TRACE.md |
| 2026-06-07 | 许明 | 补充 README.md 和 RELEASE.md | projects/class-activity-score/RELEASE.md |
| 2026-06-07 | 谭微 | 补充 TRACE.md 和 VERIFICATION-REPORT.md，验证功能通过 | projects/class-activity-score/VERIFICATION-REPORT.md |
| 2026-06-07 | 许明 | 补写 PUBLISH-TRACE.md，完成发布前最后一道文档工序 | 本文件 |

---

## 5. 验证记录

- **可运行命令**：`cd projects/class-activity-score && python3 score.py demo`
- **验证结果**（许明）：demo 输出排行榜四名成员排序正确，exit_code 0
- **验证结果**（谭微）：添加成员、添加活动、加分、排行降序排列全部通过，边界情况处理正常
- **零依赖确认**：仅使用 Python 3 标准库，无 import 外部包

**已知约束**：
- 重复成员添加只提示未阻断，如需严格去重需改造
- 数据持久化通过 class_data.json 实现，重启脚本后数据保留

---

## 6. 文件变化快照

- `score.py` — 核心计分脚本，零依赖 Python 3
- `README.md` — 项目说明和用法
- `RELEASE.md` — 发布记录
- `TRACE.md` — 项目溯源记录
- `VERIFICATION-REPORT.md` — 验证报告
- `PUBLISH-TRACE.md` — 本文件，发布溯源留档
- `LICENSE` — 开源协议

---

## 7. 后续奖励观察线索

| 字段 | 值 |
|---|---|
| 期望观察指标 | GitHub star 增量 |
| 首次观察起点 | 2026-06-07（发布日） |
| 预期价值方向 | 中小学班级活动记分场景、Python 初学者可阅读和修改的示例 |
| star 增量记录位置 | star-trend 或 project-gallery 统一跟踪 |

---

*本文件与 RELEASE-CHECKLIST.md、PROJECT-GALLERY.md、项目内 TRACE.md 保持一致*
