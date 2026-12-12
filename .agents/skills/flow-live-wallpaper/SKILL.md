---
name: flow-live-wallpaper
description: >-
  End-to-end 1080p/4K live wallpaper skill for Antigravity + Google Flow.
  Mode A generates 16:9 stills from 12 genre templates; Mode B uses images
  already in inputs/. Drives Flow's Frames to Video mode with the same still
  as both the start frame and the end frame (Veo 3.1 Lite lists this as
  Frames to Video: First and last), writes locked-camera prompts whose motion
  returns to that still, upscales one clip at a time, then strips audio and
  drops the duplicated final frame with scripts/make_seamless_loop.py.
  Crossfade (xfade) is a last resort: it ghosts butterflies, petals, and
  other moving subjects.
---

# Google Flow Live Wallpaper Automation (`flow-live-wallpaper`)

Turn idle **Google Flow** credits into **1080p / 4K silent desktop live wallpapers** that loop because the clip **starts and ends on the same still**. Generate that still from scratch, or bring your own 16:9 image. The seamless join is made in Flow, by locking the same image into both frame slots. Local FFmpeg only strips audio and drops the duplicated final frame.

## Included Reference Cookbooks (Read Before Generating Prompts!)
- **Static Wallpaper Image Prompts (5 Golden Rules + Universal Formula + 12 Genre Templates)**: [`references/image_prompt_cookbook.md`](references/image_prompt_cookbook.md)
- **Locked-Camera Micro-Motion Video Prompts (return-to-start formula + phrase bank + 12 paired prompts)**: [`references/motion_prompt_cookbook.md`](references/motion_prompt_cookbook.md)
- **Local Audio-Strip & Loop Processor**: [`scripts/make_seamless_loop.py`](../../../scripts/make_seamless_loop.py)

---

## Choose Entry Mode

- **Mode A — From Scratch (Topic/Theme → 16:9 Static Art → 4K Live Wallpaper)**:
  Use when the user asks for a theme or pack (e.g., *"Make me 3 cyberpunk rain 4K live wallpapers"*).
- **Mode B — Bring Your Own Images (`inputs/` → 4K Live Wallpaper)**:
  Use when the user already placed `.png` / `.jpg` wallpapers in `inputs/`.

---

## What Flow Calls This Mode

Checked against Google Flow Help (Create videos, Models & supported features, Credit costs). The in-product labels and the credit number shown in the prompt box win if they differ.

- **UI path**: in the prompt box, click the **model name** (the box often opens on an image model such as Nano Banana Pro) → **Video** (`视频`) → **Video Frames** / **Frames** (`帧`). Google's help names the control **Video Frames** and the feature **Frames to Video**.
- **Slots**: **`+ Add start frame`** and **`+ Add end frame`**. On the Chinese UI this skill was written against, the start slot is **`开始`**. The end slot is the second frame well; match the on-screen text (`结束`, `结束帧`, `添加结束帧`, or `+ Add end frame`).
- **Veo 3.1 - Lite** — the model matrix lists both **Frames to Video: First** and **Frames to Video: First and last** (both aspect ratios, **4s / 6s / 8s**, 720p). This is the model to use when the end slot must be there. An 8s clip is **5 credits** on Google AI Ultra and **10 credits** for other users. Lower Priority is **0 credits** for Ultra 20x subscribers and family-plan managers only.
- **Omni Flash 1.2** — the matrix lists **Frames to Video** on the web (both aspect ratios; **3–10s** for everyone, **3–15s** on AI Plus / Pro / Ultra). 720p is **3 credits per second** (an 8s clip is **24 credits**). Use it for higher fidelity only when the **end-frame slot is actually on screen**. If that slot is missing, switch to **Veo 3.1 - Lite**. A start-only clip is a different feature.
- **Retired on 5 December 2026**: Veo 3.1 - Fast, Veo 3.1 - Quality, and Omni Flash 1.1. Leave them unselected.
- **Upscale** (`下载媒体内容`, one clip at a time): **1080p** is **0 credits** for a 1–10s clip on AI Plus / Pro / Ultra. **4K** is **50 credits** flat for 1–10s and is listed for **Ultra**. Flow's own warning still applies: run one 高清重塑 at a time.
- Help pages to re-read if the picker has moved: [Create videos](https://support.google.com/flow/answer/16353334), [Models](https://support.google.com/flow/answer/16352836), [Credits](https://support.google.com/flow/answer/16526234).

---

## 5-Stage End-to-End Pipeline

### Stage 1 — Prepare & Visually QA 16:9 Static Wallpaper Plates (`inputs/`)
- **If Mode A (Generate Images)**:
  1. Read [`references/image_prompt_cookbook.md`](references/image_prompt_cookbook.md).
  2. Pick matching templates from the **12 curated genre presets**, or build a prompt with the **5 Golden Rules** and the **Universal Image Formula** (strong rim light, calm pose, 2–3 motion anchors that can travel a closed path and come back, clean 16:9, zero text/watermarks).
  3. Generate 16:9 images via the image model or Google Flow's image mode. Save them as `inputs/wall_01_*.jpg`, `inputs/wall_02_*.jpg`, ...
  4. Visually inspect every image (`read_file`) before spending video credits: clean composition, crisp brushwork, no artifacts, and motion anchors that can return to the painted position.
- **If Mode B (User-Provided Images)**:
  1. List and visually inspect each image in `inputs/` (`read_file`).
  2. Name 2–3 elements that can move and then **come back** to where they are painted (hair, a completed blink, butterflies that circle, petals that drift inside the frame, rain already in the shot, steam, lanterns, embers).

### Stage 2 — Write Return-to-Start Prompts & Confirm the Credit Budget (`prompts.md`)
1. Read [`references/motion_prompt_cookbook.md`](references/motion_prompt_cookbook.md).
2. For each image, copy its paired template or assemble a prompt with the formula:
   - **Block 0 (Camera Lock)**: `Locked static tripod camera, zero camera pan, zero zoom, zero tilt, zero scene drift.`
   - **Block 1 (Primary Micro-Motion)**: 1–2 gentle actions that finish in the opening pose (a blink that ends open if the still is open, hair that settles back).
   - **Block 2 (Ambient Atmosphere)**: 1–2 cues on closed paths (butterflies circle and return, petals stay inside the frame and come back, embers do not stream out).
   - **Block 3 (Fidelity Anchor)**: Preserve brushwork, lighting, and facial or architectural identity.
   - **Block 4 (Shared End Frame)**: Say that the same image is the last frame, and that by the final frame the picture matches the opening image.
3. Keep camera-move words, exits, and half-finished actions out of the prompt. A later crossfade will not repair them: it double-exposes whatever is still moving at the join.
4. Read the logged-in credit balance and confirm **Visible Watermark (`可见水印`)** is off. Quote the cost shown in the prompt box. The published schedule (re-check it; Google changes it) for **16:9 · 720p · 8s · x1** with **both** frame slots filled:
   - `Veo 3.1 - Lite`: **5 credits** (Ultra) or **10 credits** (other users). This is the default when you need **First and last**.
   - `Omni Flash 1.2`: **24 credits** (3 per second × 8) when the end-frame slot is visible.
   - Upscale: **1080p = 0** on Plus/Pro/Ultra for 1–10s; **4K = 50** on Ultra for 1–10s.

### Stage 3 — Put the Same Image in Both Frame Slots, Then Generate
Drive the logged-in Flow project (`https://flow.google.com/project/...`) with `chrome-devtools` or the browser subagent. Submit **only `wall_01` first**.

1. Open the project. In the prompt box, click the **model name**. Choose **Video** (`视频`), then **Frames** / **Video Frames** (`帧`).
2. Set **16:9**, **720p**, **8 seconds** (`8 秒`), **x1**. Select **Veo 3.1 - Lite** (First and last), or **Omni Flash 1.2** if its end-frame slot is on screen. Leave retired models unselected. Confirm **可见水印** is off.
3. Confirm **two** frame slots are visible before any upload. If you only see a start slot, switch the model to **Veo 3.1 - Lite** and look again. Stop and tell the user if the end slot still does not appear.
4. Fill **both** slots with the **same file**:
   - Click **`+ Add start frame`** (`开始`). Upload `inputs/wall_01_*.jpg` through the file picker (or drag that file). Wait until the slot shows a thumbnail.
   - Click **`+ Add end frame`**. Upload that **same file** again, or select the asset Flow just stored from the first upload. Use the file on disk. Flow must not invent a second image, a crop, or a different frame.
5. **Hard gate — screenshot both slots before Generate.** Read the screenshot. All of these have to be true:
   - The start slot shows a thumbnail, and the placeholder text is gone.
   - The end slot shows a thumbnail, and the placeholder text is gone.
   - The two thumbnails are the same wallpaper as `inputs/wall_01_*.jpg` (same subject, crop, and palette).
   - If either slot is empty, still shows `+ Add …`, or shows a different picture, fix that slot and take another screenshot. Leave **Generate** (`生成`) unclicked until this passes.
6. Paste the return-to-start prompt for `wall_01`. The prompt describes the path between two copies of the same image.
7. Click **Generate** for `wall_01` only. When it finishes (~the usual generation wait), compare the opening of the clip with the ending:
   - Scrub to the first moment and the last moment, or extract frame 0 and the last frame and `read_file` both.
   - They should both match the input still. A last frame that has wandered means the end slot was not applied. Regenerate with both slots filled. Do not paper over that miss with `xfade`.
8. For a batch of 3 or more, show the user the first clip before queueing the rest. Repeat steps 4–7 for each later image, one generate at a time.
9. **Strict sequential upscale.** Trigger **1080p（已高清重塑, 0 credits on a qualifying plan）** or **4K（已高清重塑, 50 credits, Ultra）** on **one clip at a time**. Flow warns: *"为获得最佳效果，不要同时启动多个高清重塑作业"*. Wait until clip *k* has finished upscaling and the file is downloading before starting clip *k+1*.

### Stage 4 — Download Upscaled Clips to `raw/`
- Save every upscaled `.mp4` into `raw/` (`raw/wall_01_*.mp4`, ...).
- Extract a 6-frame contact sheet and read it:
  `ffmpeg -i raw/clip.mp4 -vf "fps=0.75,scale=640:-1,tile=3x2" -frames:v 1 raw/qa_clip.jpg`
- Confirm a locked camera, motion that is on its way back to the opening pose, and no style drift. The contact sheet's first and last tiles should look like the same still.

### Stage 5 — Strip Audio and Drop the Duplicated End Frame (`output/`)
The raw clip's last frame is the end-frame image, so it repeats frame 0. Looping that file holds the still for two frames. The default mode drops that one frame and strips audio. It does not crossfade.

```bash
python scripts/make_seamless_loop.py --in-dir raw --out-dir output
```

`python` is the Windows and cross-platform invocation. `py -3 scripts\make_seamless_loop.py` is the same script. Paths with spaces are safe.

| Mode | When | What it does |
| :--- | :--- | :--- |
| `trimlast` | **Default.** The clip was generated with the same image in both frame slots. | Strips audio. Drops the final frame. No blend, so butterflies and petals stay solid. Prints an endpoint difference; a high score means the last frame was not a copy of frame 0. |
| `bestcut` | The clip was generated **without** an end frame, and a later moment happens to look like the start. | Strips audio. Scans frames with ffmpeg `blend=difference` + `signalstats` (stdlib + ffmpeg, no numpy). Ignores the first half (`--bestcut-min-ratio`, default `0.5`) so it does not cut on the near-duplicate opening. Trims at the closest later frame. |
| `pingpong` | Breathing, a sway, or a pulse, where playing backwards is acceptable. | Forward, then reversed, with one frame removed at the turnaround. A reversed blink or butterfly reads as wrong. |
| `xfade` | **Last resort**, and only for an almost still picture (a glow, a mist) when `bestcut` cannot find a return. | Crossfades the last `--xfade` seconds (default 1.2) over the opening. Moving subjects are drawn twice, semi-transparent, at the seam. That is the ghosting this workflow exists to avoid. |

```bash
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode bestcut
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode pingpong
python scripts/make_seamless_loop.py --in-dir raw --out-dir output --mode xfade --xfade 1.2
python scripts/make_seamless_loop.py --self-check
```

`--self-check` builds a synthetic clip with ffmpeg `testsrc` / `geq`, then checks frame count, duration, and that the audio stream is gone. Outputs are `yuv420p` H.264 (`-crf 16`, `-movflags +faststart`) for **Wallpaper Engine**, **Lively Wallpaper**, or macOS live wallpapers. After a real clip, confirm with `ffprobe`: `0` audio streams, and `1920x1080` or `3840x2160`.
