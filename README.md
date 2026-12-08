# One Packet, One Genius Upgrade

[![make.fun · One Packet, One Genius Upgrade](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/belalharlos357-bot/one-packet-one-genius-upgrade/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/belalharlos357-bot/one-packet-one-genius-upgrade/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

比赛链接：https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8

## 作品说明

一句话，点名把一包方便面变成餐厅级一碗的单个最佳真实升级——黑蒜油（mayu）：

> Stir black garlic oil — garlic fried low until mahogany-dark — through the instant noodles, and the flat broth turns smoky, bittersweet and glossy, clinging to every strand.

- 单个升级、全句聚焦：只有黑蒜油一招，不堆配料；破折号内直接交代做法（蒜低温慢炸至红木色深），厨师认得出这是拉面店的 mayu 真招
- 生动靠具体细节：颜色（mahogany-dark）、味道（smoky, bittersweet）、光泽与口感（glossy, clinging to every strand），且有 flat → 转变的对照
- 真实可行：蒜 + 中性油今晚就能买、15–20 分钟低温慢炸至深棕近黑，拌入面汤即成；越过鸡蛋 / 奶酪 / 辣椒油的 obvious 答案

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 把终稿句写到 $ENTRY_PATH（未设则 /output/entry.txt，失败回退脚本目录 output/entry.txt）并打印路径
```

输出为单行 UTF-8 文本（终稿句 173 字符 + 行尾换行），符合 1–180 字符、
一句话口径；写入前程序会自检长度、单行与单个句末标点。

## 文件清单

- `main.py` — 评判入口：自检终稿句后写入 entry.txt
- `README.md` — 本文件（live 徽章与比赛链接）
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录与成品哈希
