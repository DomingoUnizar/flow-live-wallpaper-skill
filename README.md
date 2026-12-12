# Google Flow Live Wallpaper Automation Skill (`flow-live-wallpaper-skill`)

> 把快过期/闲置的 **Google Flow** 订阅积分，全自动变成 **1080p / 4K 无音轨无缝循环动态壁纸** 的开源 Antigravity Skill。
>
> 支持 **双模式**：没有图时，用内置 **6 大赛道 × 12 套静图生图 + 锁镜头微动态成对模板** 从零出图；已有壁纸图时，丢进 `inputs/` 自动看图写「运动后回到起点」的提示词。Google Flow 用 **同一张静图同时作为开始帧和结束帧**（Frames to Video / First and last）生成 8 秒视频，再逐条 1080p/4K 超分。本地 FFmpeg 只负责去音轨，并丢掉与开头重复的最后一帧。

---

## 实测效果预览（4K 生成 · 无缝循环）

| 实测样例 1：逆光花冠蝴蝶少女 (`01_sunlit_butterfly_crown`) | 实测样例 2：暗调繁花逆光眨眼少女 (`02_chiaroscuro_peony_blink`) |
| :---: | :---: |
| ![wall_01 4K contact sheet](examples/qa_wall_01_4k.jpg) | ![wall_02 4K contact sheet](examples/qa_wall_02_4k.jpg) |
| 镜头全锁 · 水晶蝴蝶在画面内绕飞后回到原位 · 金发与白花摆回 | 镜头全锁 · 琥珀金眸缓闭再睁回 · 花瓣在画面内绕回原位 |

- 轻量化演示连播视频（两段无缝循环各播 2 遍，已压缩方便在线预览）：[`examples/showcase_demo_1080p.mp4`](examples/showcase_demo_1080p.mp4)
- 两张实测 16:9 高清静图底图：[`inputs/wall_01_butterflies.jpg`](inputs/wall_01_butterflies.jpg) · [`inputs/wall_02_peonies.jpg`](inputs/wall_02_peonies.jpg)

---

## 核心亮点

1. **内置「生图 + 锁镜头微动态」双提示词库（告别盲试浪费积分）**
   - **生图 5 条黄金法则 + 万能填空公式**：[`references/image_prompt_cookbook.md`](.agents/skills/flow-live-wallpaper/references/image_prompt_cookbook.md) — 专门针对动态壁纸优化（16:9 留白、强逆光/明暗对比、预埋 2–3 个微动锚点、静态稳姿态、零文字水印）。
   - **锁镜头微动态公式 + 回到起点的词库**：[`references/motion_prompt_cookbook.md`](.agents/skills/flow-live-wallpaper/references/motion_prompt_cookbook.md) — 零推拉摇移，蝴蝶绕回、花瓣不飞出画面、眨眼要闭完再睁回。同一张图锁在首帧和尾帧上，运动必须在结尾回到这张图。
2. **6 大热门壁纸赛道 × 12 套开箱即用成对模板**
   | 赛道 | 模板 ID | 中文名称 | 核心微动设计 |
   | :--- | :--- | :--- | :--- |
   | 光影二次元人像 | `01_sunlit_butterfly_crown` | 逆光花冠蝴蝶少女（实测标杆） | 水晶蝴蝶绕回原位、金发与白花摆回、金冠反光回到开场 |
   | 光影二次元人像 | `02_chiaroscuro_peony_blink` | 暗调繁花逆光眨眼少女（实测标杆） | 眨眼闭完再睁回、花瓣在画面内绕回、叶影回到原位 |
   | 吉卜力/新海诚风景 | `03_summer_coastal_train` | 盛夏海边铁道与积雨云 | 草浪起伏后回位、海面波光回到开场、积雨云短移后返回 |
   | 吉卜力/新海诚风景 | `04_rainy_shrine_lanterns` | 雨夜神社石阶与暖光灯笼 | 雨丝在画面内循环、灯笼火光摇回、红叶原位轻颤 |
   | 赛博霓虹雨夜 | `05_neon_alley_noodle_shop` | 霓虹雨巷深夜拉面店 | 雨丝与积水倒影回到开场、热气回卷成原来的一缕 |
   | 赛博霓虹雨夜 | `06_cyber_rooftop_skyline` | 赛博摩天楼雨夜天台 | 风衣下摆扬起后落下、远处光点原地轻闪 |
   | 东方古风/水墨 | `07_misty_jiangnan_tea_pavilion` | 烟雨江南临水茶亭 | 晨雾与垂柳摆回、涟漪平复、茶壶白烟回到原状 |
   | 东方古风/水墨 | `08_crimson_maple_swordswoman` | 红枫古寺白衣侠女 | 红枫在画面内绕回、衣袖发带扬起后落回、青烟回卷 |
   | 暗黑奇幻/史诗 | `09_moonlit_cathedral_embers` | 残月哥特废墟与余烬 | 余烬升起后回到原分布、流云返回、残旗摆回 |
   | 暗黑奇幻/史诗 | `10_bioluminescent_crystal_cave` | 幽蓝发光水晶森林 | 荧光孢子绕回、水潭波纹平复、水晶光回到原亮度 |
   | 极简治愈窗景 | `11_lofi_rainy_window_cat` | 雨夜书桌窗台橘猫 | 雨珠回到原位、橘猫呼吸摆尾后趴回、黑胶转满一圈、热茶白汽回卷 |
   | 极简治愈窗景 | `12_snowy_cabin_fireplace` | 雪夜木屋窗外飘雪 | 雪花在窗内绕回、炉火跳回原亮度、热可可白汽回卷 |
3. **首尾同一张图的 Google Flow 生成（循环在生成时就成立）**
   - 模式名称以 Google 帮助页为准：**Video Frames / Frames to Video**。槽位是 **`+ Add start frame`（开始）** 和 **`+ Add end frame`（结束帧）**。两个槽放**同一张**底图，生成前核对两张缩略图一致再点生成。
   - **Veo 3.1 - Lite** 的功能表明确写了 **Frames to Video: First and last**（4/6/8 秒，16:9 与竖屏都支持）。需要锁定结束帧时用它。
   - **Omni Flash 1.2** 在网页端提供 **Frames to Video**（无订阅 3–10 秒，AI Plus/Pro/Ultra 可到 15 秒）。只有界面上真的出现结束帧槽时才用它；没有结束帧槽就改回 Lite。
   - **Veo 3.1 Fast、Veo 3.1 Quality、Omni Flash 1.1 已于 2026-12-05 退役**，不要再选。
   - 先核对余额和可见水印，试跑第 1 条，确认成片开头和结尾都是这张静图，再排队后面的。
   - **严格串行超分**：一次只开一条 `1080p 已高清重塑` 或 `4K 已高清重塑`。
   - **积分以提示框 Settings 里的数字为准**（Google 会改；下面是帮助页 [Credits](https://support.google.com/flow/answer/16526234) 在 2026-12 的公开价，16:9 · 720p · 8 秒 · x1，且首尾帧都已填上）：
     - `Veo 3.1 - Lite`：Ultra **5** 积分，其他用户 **10** 积分。Ultra 20x 与家庭组管理员的 Lower Priority 为 **0**。
     - `Omni Flash 1.2`：720p 为 **3 积分/秒**，8 秒即 **24** 积分。
     - `1080p 超分`：AI Plus/Pro/Ultra 上 1–10 秒为 **0** 积分。`4K 超分`：Ultra，1–10 秒 **50** 积分。
4. **本地只做两件轻活：去音轨 + 丢掉重复的最后一帧**
   - 首尾帧生成的成片，最后一帧就是开头那张图。直接循环会把这张静图多停一帧。[`scripts/make_seamless_loop.py`](scripts/make_seamless_loop.py) 默认 `--mode trimlast`：`-an` 去掉音轨，再删掉最后一帧。中间没有叠化，蝴蝶和花瓣不会变成半透明重影。
   - 这条片子当初**没锁结束帧**时，用 `--mode bestcut`：用 FFmpeg 的帧差（`blend=difference` + `signalstats`，只要标准库和 FFmpeg）在后半段找最像第 0 帧的位置切开。
   - `--mode pingpong` 适合呼吸、摆动、光脉冲这种倒放也说得通的画面。倒放的眨眼和倒飞的蝴蝶会看起来不对。
   - `--mode xfade` 仍保留，但是**最后手段**。它把结尾 1.2 秒叠到开头 1.2 秒上，运动主体会在接缝处出现两个半透明副本。只有画面几乎静止（光晕、雾气），并且 bestcut 也找不到回归点时，才用它。
   - 输出 `yuv420p` H.264，可直接放进 **Wallpaper Engine** / **Lively Wallpaper**。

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
│               └── motion_prompt_cookbook.md        # 锁镜头微动态公式（含回到起点）+ 词库 + 12 套视频提示词
├── scripts/
│   ├── make_seamless_loop.py                        # 去音轨；默认丢掉重复尾帧。另有 bestcut / xfade / pingpong
│   └── test_make_seamless_loop.py                   # ffmpeg 合成片段自检（帧数、时长、无音轨）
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
  > 「用 `flow-live-wallpaper` Skill，帮我按赛博朋克雨夜和东方水墨各生成 1 张 16:9 静图，验图没问题后用同一张图作为 Google Flow 的开始帧和结束帧，转成 4K 无音轨循环动态壁纸。」
- **模式 B（已有图，批量转 4K 动态壁纸）**：
  把你的 16:9 壁纸放到 `inputs/` 文件夹，直接说：
  > 「用 `flow-live-wallpaper` Skill，把 `inputs/` 里的图逐张看图写回到起点的锁镜头提示词，同一张图放进 Flow 的开始帧和结束帧，生成并超分，再本地去音轨、丢掉重复尾帧。」

### 4. 单独运行本地后处理
原始视频已经在 `raw/` 时：

```bash
# 默认：首尾帧成片。去音轨，丢掉与第 0 帧重复的最后一帧（蝴蝶/花瓣/眨眼都走这条）
python scripts/make_seamless_loop.py --in-dir raw --out-dir output

# 没锁结束帧时的退路：在后半段找最像开头的一帧切开
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode bestcut

# 倒放说得通时：呼吸、摆动、光脉冲
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode pingpong

# 最后手段：尾首叠化。运动主体会在接缝处出现半透明重影，只适合几乎静止的光晕/雾气
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode xfade --xfade 1.2

# 自检：用 ffmpeg 合成一段带音轨的测试片，核对输出帧数、时长、以及音轨已去掉
python scripts/make_seamless_loop.py --self-check
```

Windows 上同样用 `python scripts\make_seamless_loop.py`，也可以用 `py -3`。路径里有空格不用加额外转义。需要本机 `ffmpeg` 和 `ffprobe` 在 PATH 里。

### 5. 几种接缝的取舍

| 做法 | 结果 |
| :--- | :--- |
| 同一张图放进开始帧和结束帧，再用 `trimlast` | 片子本身从这张图开始、在这张图结束。删掉重复的最后一帧后，循环不会在静图上停两下，也没有叠化重影。 |
| 只填了开始帧，再用 `bestcut` | 在后半段找和开头最像的帧切开。找得到就接得上；整段都在往一个方向走时，切口仍会跳，脚本会打出警告。 |
| `pingpong` | 正放再倒放。摆动和呼吸自然，蝴蝶倒飞、眨眼倒放不自然。 |
| `xfade` | 把两段不同的画面融在一起。发丝这类细变化有时还能看，蝴蝶、花瓣、落叶会在接缝处叠成两个半透明的自己。 |

---

## License
MIT
