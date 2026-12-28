## 多人联机试玩评审 · 珊瑚湾接力拼图

本批可供 1 套，额外现成库存 0 套。交付类别仅为试玩评审。自制固定版本 RP-1.1.0+28，场景 reef-06，采用本机 WebSocket 服务和两个独立 Chrome 上下文。4 组对照、8 条评审，每条独立复测 3 次，共 24 个房间。受控 Agent 依据实际操作撰写评价，无真人受访者。

解压双击 R16757/index.html 离线浏览，R16757/index.csv 为索引，R16757/versions.csv 固定版本摘要和环境，R16757/reviews.jsonl 按行记录视角、事件、评论、影响与建议。R16757/repro/guide.md 说明步骤，R16757/repro/runs.csv 逐房间列预期和实测。

抽查 R05，RP-1.1.0+28 / reef-06，A 视角，事件 c1-1-06，服务端时间 1798439646375 ms（Unix）。A 断线后 B 补第二片，A 重连获得 AB，点击嵌入被拒，持棒权仍属 B。R16757/evidence/c1-1.json 可与 R16757/evidence/c1-1-06-A.png 和 R16757/evidence/c1-1-06-B.png 互查。三轮均未越权，按钮仍显得可点，建议提前显示等待原因。对照 R06 由 B 落子则到 ABB。

## 字段和复核范围

以上路径从仓库根目录算起。review_id 关联索引、评语和复现表，paired_review 指向对照条目。build_id 与 scene_id 固定测试对象，viewer 是观察席，actions 为操作串，event_ms 为首轮关键事件时间。runs 列出三轮 room、日志路径和三个 event_ids。日志 server 是权威序列，clients 为两席实际接收列表，shots 映射截图。seq 是房内顺序，server_ms、received_ms 是 Unix 毫秒时间，不用两端时间差估算网络质量。owner 是持棒席，placed 是已嵌入顺序。

在仓库根运行 python R16757/audit.py 核验事件、权限、离线和重同步。只需要 Python 标准库。交付包含观察证据，不分发测试对象源码，不能从本包重开服务器。只覆盖双席本地测试，不推断公网质量。
