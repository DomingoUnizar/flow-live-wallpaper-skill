# Google Flow Live Wallpaper Automation Skill (`flow-live-wallpaper-skill`)

> 把快过期/闲置的 **Google Flow** 订阅积分，全自动变成 **1080p / 4K 无音轨无缝循环动态壁纸** 的开源 Antigravity Skill。
>
> 支持 **双模式**：没有图时，用内置 **6 大赛道 × 12 套静图生图 + 锁镜头微动态成对模板** 从零出图；已有壁纸图时，丢进 `inputs/` 自动看图写防漂移提示词、驱动 Google Flow 串行生成与 1080p/4K 超分，并由本地 FFmpeg 一键去音轨 + 无缝循环成片。

---

## 实测效果预览（4K 生成 · 无缝循环）

| 实测样例 1：逆光花冠蝴蝶少女 (`01_sunlit_butterfly_crown`) | 实测样例 2：暗调繁花逆光眨眼少女 (`02_chiaroscuro_peony_blink`) |
| :---: | :---: |
| ![wall_01 4K contact sheet](examples/qa_wall_01_4k.jpg) | ![wall_02 4K contact sheet](examples/qa_wall_02_4k.jpg) |
| 镜头全锁 · 三只水晶蝴蝶带星尘翩飞 · 金发与白花轻摆 | 镜头全锁 · 琥珀金眸自然缓闭再睁眼 · 粉色花瓣与树影轻飘 |

- 轻量化演示连播视频（两段无缝循环各播 2 遍，已压缩方便在线预览）：[`examples/showcase_demo_1080p.mp4`](examples/showcase_demo_1080p.mp4)
- 两张实测 16:9 高清静图底图：[`inputs/wall_01_butterflies.jpg`](inputs/wall_01_butterflies.jpg) · [`inputs/wall_02_peonies.jpg`](inputs/wall_02_peonies.jpg)

---

## 核心亮点

1. **内置「生图 + 锁镜头微动态」双提示词库（告别盲试浪费积分）**
   - **生图 5 条黄金法则 + 万能填空公式**：[`references/image_prompt_cookbook.md`](.agents/skills/flow-live-wallpaper/references/image_prompt_cookbook.md) — 专门针对动态壁纸优化（16:9 留白、强逆光/明暗对比、预埋 2–3 个微动锚点、静态稳姿态、零文字水印）。
   - **锁镜头微动态 4 段式公式 + 模块化微动词库**：[`references/motion_prompt_cookbook.md`](.agents/skills/flow-live-wallpaper/references/motion_prompt_cookbook.md) — 严控零推拉摇移，覆盖发丝、眨眼、蝴蝶、花瓣、细雨、水波、热气、霓虹、余烬等常见元素，自带避坑负向规则。
2. **6 大热门壁纸赛道 × 12 套开箱即用成对模板**
   | 赛道 | 模板 ID | 中文名称 | 核心微动设计 |
   | :--- | :--- | :--- | :--- |
   | 光影二次元人像 | `01_sunlit_butterfly_crown` | 逆光花冠蝴蝶少女（实测标杆） | 水晶蝴蝶翩飞、金发与白花微摆、金冠反光 |
   | 光影二次元人像 | `02_chiaroscuro_peony_blink` | 暗调繁花逆光眨眼少女（实测标杆） | 琥珀金眸缓闭再睁、花瓣缓飘、斑驳叶影微动 |
   | 吉卜力/新海诚风景 | `03_summer_coastal_train` | 盛夏海边铁道与积雨云 | 海面波光闪烁、前景草浪起伏、远云慢飘 |
   | 吉卜力/新海诚风景 | `04_rainy_shrine_lanterns` | 雨夜神社石阶与暖光灯笼 | 细雨涟漪、纸灯笼烛火轻摇、红叶微颤 |
   | 赛博霓虹雨夜 | `05_neon_alley_noodle_shop` | 霓虹雨巷深夜拉面店 | 斜落雨丝、霓虹积水倒影微漾、拉面热气上升 |
   | 赛博霓虹雨夜 | `06_cyber_rooftop_skyline` | 赛博摩天楼雨夜天台 | 风衣下摆微扬、远景全息光束与车流慢移 |
   | 东方古风/水墨 | `07_misty_jiangnan_tea_pavilion` | 烟雨江南临水茶亭 | 晨雾慢漫、垂柳拂水起涟漪、茶壶袅袅白烟 |
   | 东方古风/水墨 | `08_crimson_maple_swordswoman` | 红枫古寺白衣侠女 | 漫天红枫缓飘、衣袖发带微扬、香炉青烟 |
   | 暗黑奇幻/史诗 | `09_moonlit_cathedral_embers` | 残月哥特废墟与余烬 | 金色火星余烬缓升、月影流云、残旗轻摆 |
   | 暗黑奇幻/史诗 | `10_bioluminescent_crystal_cave` | 幽蓝发光水晶森林 | 荧光孢子浮升、镜面水潭微泛波纹、水晶呼吸光 |
   | 极简治愈窗景 | `11_lofi_rainy_window_cat` | 雨夜书桌窗台橘猫 | 窗玻璃雨滴滑落、橘猫呼吸摆尾、黑胶慢转、热茶白汽 |
   | 极简治愈窗景 | `12_snowy_cabin_fireplace` | 雪夜木屋窗外飘雪 | 窗外细雪斜飘、壁炉火光轻跳、热可可白汽 |
3. **防风控 + 防踩坑的 Google Flow 自动化规范**
   - 自动核对余额与可见水印开关，先试跑第 1 条验收再批量排队。
   - **严格串行超分**：逐条触发 `1080p 已高清重塑（免费 0 积分）` 或 `4K 已高清重塑（50 积分/条）`，规避 Flow 并发超分报错。
   - **实测积分参考（Frames 首帧模式 · 16:9 · 8 秒 · x1）**：
     - `Omni 1.2 Flash`：24 点/条（推荐默认，画质稳、速度快）
     - `Veo 3.1 - Lite`：5 点/条（极低成本批量跑图）
     - `1080p 超分`：免费（0 点） · `4K 超分`：50 点/条
4. **本地一键去音轨 + 无缝循环（零剪辑软件）**
   - 内置 [`scripts/make_seamless_loop.py`](scripts/make_seamless_loop.py)，自动剥离音频轨（`-an`），支持 `xfade` 尾首 1.2s 隐形叠化循环和 `pingpong` 往复循环，输出 `yuv420p` H.264，直接拖进 **Wallpaper Engine** / **Lively Wallpaper** 即可当桌面壁纸。

---

## 目录结构

```text
flow-live-wallpaper-skill/
├── .agents/
│   └── skills/
│       └── flow-live-wallpaper/
│           ├── SKILL.md                             # Antigravity 主自动化工作流指令
│           └── references/
│               ├── image_prompt_cookbook.md         # 16:9 生图 5 法则 + 万能公式 + 12 套静图提示词
│               └── motion_prompt_cookbook.md        # 锁镜头微动态 4 段公式 + 模块化词库 + 12 套视频提示词
├── scripts/
│   └── make_seamless_loop.py                        # 本地 FFmpeg 批量去音轨 + 无缝循环脚本
├── inputs/                                          # 放 16:9 静态壁纸底图（内置 2 张实测底图）
├── examples/                                        # 4K 抽帧验片图 + 1080p 连播演示视频
├── prompts.md                                       # 当前批次的任务提示词清单
└── README.md
```

---

## 快速上手

### 1. 环境依赖
- **Antigravity IDE**（已开启本机 Chrome 调试 / 浏览器自动化，且已在 Chrome 登录 [Google Flow](https://flow.google.com/)）
- **Python 3.9+** 与 **FFmpeg**（用于本地去音轨与无缝循环）

### 2. 安装 Skill
将本项目中的 `.agents/skills/flow-live-wallpaper/` 复制到你的工作区 `.agents/skills/` 目录（或全局技能目录），直接克隆本仓库即可开箱使用：

```bash
git clone https://github.com/10291124jcjc-dotcom/flow-live-wallpaper-skill.git
cd flow-live-wallpaper-skill
```

### 3. 在 Antigravity 中一句话触发
- **模式 A（没图，从零生成一整套 4K 动态壁纸）**：
  > 「用 `flow-live-wallpaper` Skill，帮我按赛博朋克雨夜和东方水墨各生成 1 张 16:9 静图，验图没问题后走 Google Flow 转成 4K 无音轨无缝循环动态壁纸。」
- **模式 B（已有图，批量转 4K 动态壁纸）**：
  把你的 16:9 壁纸放到 `inputs/` 文件夹，直接说：
  > 「用 `flow-live-wallpaper` Skill，把 `inputs/` 里的图逐张看图写锁镜头微动态提示词，跑 Google Flow 生成并超分到 4K（或免费 1080p），最后本地去音轨做成无缝循环成片。」

### 4. 单独运行本地无缝循环后处理脚本
如果你已经手动从 Google Flow 下载了原始视频到 `raw/`，可直接一键批处理：

```bash
# 默认模式：尾首 1.2 秒隐形叠化无缝循环 + 剥离音轨（适合发丝/蝴蝶/花瓣/雨丝/眨眼）
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --xfade 1.2 --mode xfade

# 往复模式：正放 + 倒放零接缝循环（适合水波/呼吸光效/草浪）
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode pingpong
```

---

## License
MIT
