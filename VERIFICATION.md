# 验证报告 — One Packet, One Genius Upgrade V1

比赛：`u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8`（$2 付 1 名，免费）
时间：opensAt 2026-12-08 08:00 CST；R1 2026-12-08 16:00 CST；截止 2026-12-09 08:00 CST
状态：仅构建 + 验证，未提交、未建仓、未改 loop-state.json。已交 0/6。

## 终稿句（173 字符）

> Stir black garlic oil — garlic fried low until mahogany-dark — through the instant noodles, and the flat broth turns smoky, bittersweet and glossy, clinging to every strand.

单个升级：黑蒜油（mayu）。厨师认「真招」：拉面店经典收尾油；
食评人「尝得到」：红木色（颜色）、烟熏微苦（味道）、油亮裹面（光泽与口感）。

## 候选与淘汰（7 条，按评委 5 条逐条打分，5 分制）

评委判定顺序：① 一句生动、单个最佳真实升级、指向方便面这一碗
② 真实厨房可行、厨师尊重的真提升 ③ 生动（香气/口感/声音/颜色/味道具体到场）
④ 一句话内、措辞精确有节奏、无填充陈词 ⑤ 新鲜（越过鸡蛋/奶酪/辣椒油）

| 候选 | ① | ② | ③ | ④ | ⑤ | 结论 |
|---|---|---|---|---|---|---|
| C1 味噌黄油 Melt a knob of miso butter…（163 字符） | 4 | 5 | 4 | 4 | 3 | 强对照。真招可行，但味噌黄油是厨师熟知招式，新鲜度封顶；「taste slow-cooked」是断言无机制 |
| C2 蛋黄乳化 Whisk an egg yolk with hot noodle broth…（168 字符） | 5 | 5 | 4 | 4 | 4 | 亚军。质地生动（glossy/clings/silky），但颜色与香气薄，且仍带「鸡蛋答案」影子，新鲜度输 C3 |
| **C3 黑蒜油（终稿，173 字符）** | **5** | **5** | **5** | **5** | **5** | **胜出。mayu 是拉面内行招；颜色+味道+光泽+裹面四路细节齐全；破折号交代做法，精确无填充** |
| C4 鸡油激香 Bloom the seasoning packet in sizzling chicken fat…（153 字符） | 5 | 4 | 5 | 4 | 4 | 强但输②：鸡油常需现炼或专程买，今晚可行性不如蒜+油人人有；颜色/味道具体度输 C3 |
| C5 发酵酸汤 Splash a spoonful of fermented pickle brine…（136 字符） | 4 | 3 | 3 | 4 | 4 | 淘汰②③：只提亮酸度，不构成餐厅级深度；「alive」含糊 |
| C6 焦葱油 Spoon over scallion oil…charred…（139 字符） | 4 | 4 | 3 | 3 | 2 | 淘汰④⑤：「wok station」是比喻填充；葱油接近辣椒油家族，不够新鲜 |
| C7 焦黄油 Brown a spoonful of butter…（136 字符） | 4 | 4 | 3 | 3 | 3 | 淘汰③⑤：nutty/toasty/rounded 偏泛；焦黄油人人熟知，不够「天才一招」 |

## 验证逐项结果

### 1. 编译与双跑一致性 — PASS

- `python3 -m py_compile main.py` 通过。
- 沙盒实跑两次（`ENTRY_PATH=output/entry.txt`），两次 `entry.txt` 逐字节一致（`cmp` 无差异）：
  - run1 sha256：`7213a031ef21470dc84800bb4bb0fe16c0b707540496f821552b440f1b8f7c4f`
  - run2 sha256：`7213a031ef21470dc84800bb4bb0fe16c0b707540496f821552b440f1b8f7c4f`
- 附加路径验证：默认路径（无 `ENTRY_PATH`）成功写入 `/output/entry.txt`；
  强制主路径失败时成功回退脚本目录 `output/entry.txt`；三处哈希一致（同上）。

### 2. 字符 / 编码 / 一句话核查 — PASS

- 终稿句：173 字符（目标区间 120–175 内；门检 1–180 内）。
- 文件：174 字符（含 1 个行尾换行）、178 字节、单行。
- UTF-8 解码通过（句中两个 em dash 各占 3 字节，句子 UTF-8 字节数 177）。
- 句末标点计数 = 1（单个 `.`），确为一句话；无内嵌换行。

### 3. 对抗自检（按评委 5 条顺序两两判定）— 终稿胜强对照

- 弱对照：`Add a boiled egg to your instant noodles and it will taste much better and more like a restaurant meal.`
  终稿胜：① 弱对照虽指向面碗但毫无生动；② 煮蛋只是加料、提升有限，厨师无感；
  ③ 零感官细节；④「much better」是填充；⑤ 鸡蛋是最 obvious 答案。五条全输。
- 中对照：`Add chili oil and chopped scallions to the instant noodles for a spicy, fragrant bowl that tastes fresh and exciting.`
  终稿在①即胜：中对照堆两样（辣椒油+葱花）违反「单个升级」聚焦要求；
  且⑤辣椒油是点名 obvious 答案；③「fresh and exciting」空泛。判定顺序下第一条即分胜负。
- 强对照（C1 味噌黄油）：`Melt a knob of miso butter into the hot instant noodles and the broth turns nutty, savory and glossy, with a fermented depth that makes the bowl taste slow-cooked.`
  ①② 双方均过（单个真招、今晚可行）。③ 终稿胜：mahogany-dark（颜色）+ smoky/bittersweet
  （味道）+ glossy/clinging（光泽与口感）四路到场，对照只有味道一路且「slow-cooked」抽象。
  ④ 终稿窄胜：破折号内交代机制（低温慢炸至深色），对照以断言收尾。⑤ 终稿胜：
  mayu 是拉面内行秘招，味噌黄油是见多识广厨师早已想到的招式。**终稿胜强对照（③⑤决定性）。**

### 4. 事实核查 — PASS（真实技法，无编造）

- 黑蒜油（mayu）是真实拉面技法：蒜末在油中低温慢煮，由金黄转深棕至近黑，搅打成
  深色油亮的油，淋在拉面上；风味为烟熏、微苦、烘烤香。来源：
  - https://noids.co/blogs/news/black-garlic-oil （蒜油慢煮至深棕近黑、约 20 分钟、淋拉面）
  - https://samoramen.com/toppings/mayu/ （蒜油炸 15–20 分钟至近黑、苦香、点在豚骨面上）
  - https://madguru.dk/opskrift/mayu-sort-ristet-hvidloegsolie/?lang=en （九州拉面传统、微苦近烟熏、改变整碗）
- 食材今晚可买：蒜 + 中性油（可选芝麻油提香），任意超市可得；做法 15–20 分钟低温慢炸，
  无特殊设备。终稿「fried low until mahogany-dark」与真实火候守则一致（低温、至深棕，
  不可焦糊发涩）。拌入热面汤后油膜裹面，「clinging to every strand」符合实际口感。
- 无不存在的技法/食材；单个升级，未堆料；无给评委的元话术。

### 5. 成品哈希（测交一致门禁）

- `main.py` sha256：`49ae120f24a9801d58c91a6e61bbc18faa623c05b49b140c2338d86393c8fa06`
- `entry.txt` sha256：`7213a031ef21470dc84800bb4bb0fe16c0b707540496f821552b440f1b8f7c4f`
- 验证后未再改 `main.py`；提交前须校验提交文件与上哈希完全一致。

## 构建记录（入口文件 ≥2 条真实写入）

1. 首版 write 全文：初稿句 202 字符，自检拦截（`sentence length 202 outside 1-180`），
   该版若提交将永不被评判。
2. 真实改进 edit：收紧中段措辞（删 `a spoonful of` / `steaming` / `salty`），
   202 → 173 字符，保留 mahogany-dark / smoky / bittersweet / glossy / clinging 全部感官锚点，
   节奏更紧。edit 后重跑全部验证（见上），哈希锁定。

## 名次估算（如实标注）

付 1 名、全场约 1,667 条，期望最低：本地自检胜强对照只说明句子过硬，
盲评（chef+food writer）口味不可本地复现，本地胜出 ≠ 线上第 1。
**标注：可跳过**——$2 单奖、千分之一量级命中率，不值得占用提交额度焦虑；
若 LI 决定提交，本包已过全部本地门禁，可直接走提交流程（须 LI 确认）。
