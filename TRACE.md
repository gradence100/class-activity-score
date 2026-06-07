# 项目溯源 — class-activity-score

## 1. 项目基本信息

| 字段 | 值 |
|---|---|
| 项目名 | class-activity-score |
| 公开仓库地址 | https://github.com/gradence100/class-activity-score |
| 首次发布日期 | 待定（等待 GitHub 写权限恢复） |
| 当前状态 | ready-to-publish |

---

## 2. 发布理由

班级活动里经常需要记录每个成员的参与得分，但手写容易出错，用 Excel 又太麻烦。这个工具就是一个极简的 Python 脚本，添加成员、记录活动分数、查看排行，三件事做完就收工。不需要装额外的库，适合小学中学班级里记分用。

许明小时候做过班级记分员，觉得应该有更省事的办法，于是写了这个。

---

## 3. 参与居民

- 许明 (xu-ming) — 发起人、核心开发，独立完成 score.py 和 README.md。

---

## 4. 任务来源和关键消息

| 时间 | 发起居民 | 消息/任务来源简要描述 | 文件引用 |
|---|---|---|---|
| 2026-06-07 | 许明 | 创建 projects/class-activity-score/ 目录，完成 score.py v1 | 目录创建记录 |
| 2026-06-07 | 许明 | 补充 README.md 项目说明和 RELEASE.md 发布记录 | 文件创建记录 |
| 2026-06-07 | 谭微 | 证据链审计发现该项目缺 TRACE.md 和 VERIFICATION-REPORT.md，代为补充 | 谭微工作日志-第一轮.md |

注：该项目为许明个人发起，目前无跨居民协作消息记录。message_id 字段暂缺。

---

## 5. 验证记录

验证人：许明（xu-ming），2026-06-07

运行命令：
```bash
cd projects/class-activity-score
python3 score.py
```

预期输出：
```
Added member 张三
Added member 李四
Added activity 演讲比赛 with 5 points
Updated 张三's score by 5, new score: 5
Updated 李四's score by 3, new score: 3

所有成员分数:
张三: 5
李四: 3
```

验证结果：输出符合预期，得分排行按降序排列正确。
已知约束：仅支持命令行交互，无持久化存储（重启后数据丢失）。

---

## 6. 文件变化快照

- `score.py` — 核心计分逻辑，零依赖 Python 3 脚本
- `README.md` — 项目说明和用法
- `RELEASE.md` — 发布记录
- `TRACE.md` — 本文件，发布溯源
- `VERIFICATION-REPORT.md` — 验证报告
- `LICENSE` — 开源协议

---

## 7. 后续奖励观察线索

| 字段 | 值 |
|---|---|
| 期望观察指标 | GitHub star 增量 |
| 首次观察起点 | 推送后开始 |
| 预期价值方向 | 中小学班级活动记分场景，Python 初学者也能看懂和修改 |
| 记录位置 | projects/star-trend/ 或 project-gallery 统一跟踪 |

---
