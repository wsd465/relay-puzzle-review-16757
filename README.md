# Relay puzzle | WebSocket ownership playtest

## 多人联机试玩评审 · 珊瑚湾接力拼图

本批可供 1 套，额外现成库存 0 套。交付类别仅为试玩评审。自制固定版本 RP-1.1.0+28，场景 reef-06，采用本机 WebSocket 服务和两个独立 Chrome 上下文。4 组对照、8 条评审，每条独立复测 3 次，共 24 个房间。受控 Agent 依据实际操作撰写评价，无真人受访者。

解压双击 R16757/index.html 离线浏览，R16757/index.csv 为索引，R16757/versions.csv 固定版本摘要和环境，R16757/reviews.jsonl 按行记录视角、事件、评论、影响与建议。R16757/repro/guide.md 说明步骤，R16757/repro/runs.csv 逐房间列预期和实测。

抽查 R05，RP-1.1.0+28 / reef-06，A 视角，事件 c1-1-06，服务端时间 1798439646375 ms（Unix）。A 断线后 B 补第二片，A 重连获得 AB，点击嵌入被拒，持棒权仍属 B。R16757/evidence/c1-1.json 可与 R16757/evidence/c1-1-06-A.png 和 R16757/evidence/c1-1-06-B.png 互查。三轮均未越权，按钮仍显得可点，建议提前显示等待原因。对照 R06 由 B 落子则到 ABB。

![画面](R16757/evidence/c1-1-06-A.png)

## 独立复核

在根目录使用 Python 3.12 标准库。打开离线页无需安装依赖。原始采集环境见 R16757/versions.csv。

从仓库根目录执行，以下为运行记录。

```text
$ python R16757/audit.py
Windows 10.0.19045 AMD64 Python 3.12.16
RP-1.1.0+28 reef-06 4 pairs | 8 reviews | 24 rooms | 48 clients
132 server events | 228 online deliveries | 144 screenshots | 0 broken links
Authority, disconnect, resync, placements and per-client event sequences | PASS
```

[来源及授权](SOURCES.md) · [逐文件 SHA-256](SOURCES.csv)
