---
name: flow-live-wallpaper
description: >-
  End-to-end 1080p/4K live wallpaper automation skill for Antigravity + Google
  Flow. Supports both Mode A (generate high-craft 16:9 static wallpaper plates
  from 12 curated genre templates + fill-in-the-blank image cookbook) and Mode B
  (bring your own static wallpapers), automatically writes locked-camera
  micro-motion prompts, drives Google Flow (Frames mode + sequential free 1080p
  or 4K upscale) with credit & trial gates, and runs local FFmpeg audio-stripping
  + seamless infinite-loop post-processing.
---

# Google Flow Live Wallpaper Automation (`flow-live-wallpaper`)

Turn idle **Google Flow** subscription credits into **1080p / 4K silent, seamlessly looping desktop live wallpapers** — either **from scratch** (generate bespoke 16:9 static illustrations first) or **from your own image folder** — using one unified Antigravity automation skill.

## Included Reference Cookbooks (Read Before Generating Prompts!)
- **Static Wallpaper Image Prompts (5 Golden Rules + Universal Formula + 12 Genre Templates)**: [`references/image_prompt_cookbook.md`](references/image_prompt_cookbook.md)
- **Locked-Camera Micro-Motion Video Prompts (4-Block Formula + Modular Phrase Bank + 12 Paired Video Prompts)**: [`references/motion_prompt_cookbook.md`](references/motion_prompt_cookbook.md)
- **Local Audio-Strip & Seamless Loop Processor**: [`scripts/make_seamless_loop.py`](../../../scripts/make_seamless_loop.py)

---

## Choose Entry Mode

- **Mode A — From Scratch (Topic/Theme → 16:9 Static Art → 4K Live Wallpaper)**:
  Use when the user asks for a theme or pack (e.g., *"Make me 3 cyberpunk rain 4K live wallpapers"* or *"Generate anime portrait live wallpapers like the showcase"*).
- **Mode B — Bring Your Own Images (`inputs/` → 4K Live Wallpaper)**:
  Use when the user already placed `.png` / `.jpg` wallpapers in `inputs/`.

---

## 5-Stage End-to-End Pipeline

### Stage 1 — Prepare & Visually QA 16:9 Static Wallpaper Plates (`inputs/`)
- **If Mode A (Generate Images)**:
  1. Read [`references/image_prompt_cookbook.md`](references/image_prompt_cookbook.md).
  2. Pick matching templates from the **12 curated genre presets** (Sunlit/Chiaroscuro Anime Portraits, Ghibli/Shinkai Scenery, Cyberpunk Rain, Guofeng Ink, Dark Fantasy, Cozy Lo-Fi Desk) or build fresh prompts using the **5 Golden Rules** & **Universal Image Formula** (strong rim light, calm static pose, 2–3 natural micro-motion anchors, clean 16:9 framing, zero text/watermarks).
  3. Generate 16:9 images via `image-generator` (Nano Banana 3) or Google Flow Image mode, save into `inputs/wall_01_*.jpg`, `inputs/wall_02_*.jpg`, ...
  4. Visually inspect every generated image (`read_file`) to confirm clean composition, crisp brushwork, no artifacts, and clear micro-motion hooks before spending video credits.
- **If Mode B (User-Provided Images)**:
  1. List and visually inspect each image in `inputs/` (`read_file`).
  2. Identify 2–3 subtle loopable elements already present in each frame (hair, eyes, butterflies, petals, rain, ripples, steam, lanterns, embers).

### Stage 2 — Write Locked-Camera Micro-Motion Prompts & Confirm Credit Budget (`prompts.md`)
1. Read [`references/motion_prompt_cookbook.md`](references/motion_prompt_cookbook.md).
2. For each image in `inputs/`, either copy its paired template prompt or assemble a tailored prompt using the **4-Block Formula** + **Modular Phrase Bank**:
   - **Block 0 (Camera Lock)**: `Locked static tripod camera, zero camera pan, zero zoom, zero tilt, zero scene drift.`
   - **Block 1 (Primary Micro-Motion)**: 1–2 subtle continuous living actions (soft breeze on hair, serene slow blink, gentle lantern flicker).
   - **Block 2 (Ambient Atmosphere)**: 1–2 slow particle/light cues (fluttering crystal butterflies, drifting petals/snow, ripples, rising steam).
   - **Block 3 (Fidelity Anchor)**: Preserve exact brushwork, lighting, facial/architectural identity of the first frame.
   - **Strictly avoid** camera pan/zoom/orbit/fast-action words that ruin seamless looping.
3. Check the user's logged-in Flow account credit balance (and confirm **Visible Watermark (`可见水印`)** is toggled OFF), then calculate and confirm total cost:
   - **Video generation (`Frames / 帧` mode, `16:9`, `720p`, `8s`, `x1`)**:
     - `Omni 1.2 Flash`: **24 credits / clip** (recommended default: high fidelity & fast).
     - `Veo 3.1 - Lite`: **5 credits / clip** (ultra-low-cost batch option).
     - `Veo 3.1 - Quality` (when available): **100 credits / clip**.
   - **Upscaling (`下载媒体内容` menu)**:
     - **1080p 已高清重塑**: **0 credits (FREE)**.
     - **4K 已高清重塑**: **50 credits / clip** (`3840×2160` crisp desktop master).

### Stage 3 — First-Clip Trial Gate & Sequential Queue in Google Flow
Drive the user's logged-in Google Flow project (`https://flow.google.com/project/...`) via `chrome-devtools` MCP (or `browser` subagent):
1. Configure settings popover: **视频 (Video)** → **帧 (Frames)** → **16:9** → **720p** → **8 秒** → **x1** → chosen model (`Omni 1.2 Flash` or `Veo 3.1 - Lite`).
2. Upload `wall_01` into the **Start Frame (`开始`)** slot, paste the `wall_01` micro-motion prompt, and submit **ONLY `wall_01` first** as a quality/budget gate.
3. Once `wall_01` finishes (~35–60s), verify motion quality (or trigger upscale and check a 6-frame contact sheet). For large batches (3+ wallpapers), report the 1st clip result before queuing the remaining clips sequentially with gentle pacing.
4. **Strict Sequential Upscale Rule**: Trigger **1080p (free)** or **4K (50 credits)** upscale **STRICTLY ONE CLIP AT A TIME**. Google Flow explicitly warns: *"为获得最佳效果，不要同时启动多个高清重塑作业"*. Wait for clip *k* to finish upscaling & downloading before triggering upscale on clip *k+1*.

### Stage 4 — Download Upscaled Clips to `raw/`
- Save every upscaled `.mp4` into `raw/` (`raw/wall_01_*.mp4`, `raw/wall_02_*.mp4`, ...).
- Extract a quick 6-frame contact sheet (`ffmpeg -i raw/clip.mp4 -vf "fps=0.75,scale=640:-1,tile=3x2" -frames:v 1 raw/qa_clip.jpg`) and visually inspect (`read_file`) to verify locked camera, natural motion, and zero art-style drift.

### Stage 5 — Local FFmpeg Post-Processing: Strip Audio + Seamless Loop (`output/`)
Run the bundled local post-processor:
```bash
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --xfade 1.2 --mode xfade
```
What `make_seamless_loop.py` does automatically on every file in `raw/`:
- **Strips audio (`-an`)** so desktop live wallpapers stay 100% silent.
- **Builds an invisible seamless loop**:
  - `--mode xfade` *(default, ideal for hair/butterflies/petals/rain/steam/blink)*: trims the last `1.2s` tail and smoothly crossfades it into the opening `1.2s` head so the ending matches frame 0 with zero jump cut.
  - `--mode pingpong` *(optional, ideal for breathing/swaying water & grass)*: forward + reversed loop.
- Outputs crisp `yuv420p` H.264 (`-crf 16`, `-movflags +faststart`) ready for **Wallpaper Engine**, **Lively Wallpaper**, or macOS live wallpapers.
- Verify with `ffprobe` (`0` audio streams, exact `1920x1080` or `3840x2160`).
