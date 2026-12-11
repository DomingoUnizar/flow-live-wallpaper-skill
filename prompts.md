# Google Flow Micro-Motion Live Wallpaper Prompts (Frames to Video, same still as start and end, 16:9, 8s)

> Global Flow Settings:
> - Mode: **Frames to Video / Video Frames（`帧`）**，同一张静图同时放入 **`+ Add start frame`（`开始`）** 和 **`+ Add end frame`（`结束` / 结束帧）**
> - Model: **Veo 3.1 - Lite**（官方功能名 **Frames to Video: First and last**；8 秒约 5 积分 / Ultra，其他用户约 10 积分）。若界面上 **Omni Flash 1.2** 确实出现了结束帧槽，可用它（8 秒 720p 约 24 积分）。Veo 3.1 Quality / Fast 与 Omni Flash 1.1 已于 2026-12-05 退役。
> - Aspect Ratio: **16:9** | Duration: **8 seconds** | Outputs: **1** | Resolution: **720p**
> - 生成前核对两个槽的缩略图是同一张底图，再点 Generate。
> - Post-Step: 逐条做 **1080p 高清重塑**（符合订阅条件时 1–10 秒为 0 积分）或 **4K**（Ultra，1–10 秒 50 积分），下载到 `raw/`，然后：
>
> ```bash
> python scripts/make_seamless_loop.py --in-dir raw --out-dir output
> ```
>
> 默认 `trimlast`：去音轨，并丢掉与第 0 帧重复的最后一帧。不要用 `xfade` 去修蝴蝶或花瓣，叠化会在接缝处叠出半透明重影。

---

## `wall_01` — 金发花冠蝴蝶少女（蝴蝶绕回原位）
```text
Locked static camera, zero camera pan or zoom. Ethereal sunlit anime live wallpaper. The same image is the first frame and the last frame. A gentle warm breeze ruffles the blonde woman's golden braids, loose curls, and white lace shoulder straps, then lets them settle back to their exact starting positions. Her eyes stay peacefully closed the whole time. Two or three translucent iridescent crystal-white butterflies circle slowly around her hair and wildflowers, never leaving the frame, and glide back to their exact starting positions. Light on her antique gold floral crown and the foreground white blossoms shimmers and returns to the opening sparkle. Keep the deep cobalt sky, stone palace arch, and painterly anime style stable. By the final frame the picture matches the opening image.
```

## `wall_02` — 暗调繁花逆光眨眼少女（眨眼完成，花瓣绕回）
```text
Locked static camera, zero camera movement. Intimate chiaroscuro painterly anime live wallpaper. The same image is the first frame and the last frame. The young blonde woman begins with open luminous amber-gold eyes, slowly closes them in one serene blink, and opens them again so her eyes finish exactly as they began. Soft hair at her cheeks and the pink peonies and crimson roses woven into her hair sway in a warm breeze and settle back to their opening positions. Dappled sunlight shifts slightly across her cheek and returns. Two tiny soft-focus pink petals drift in a small closed loop inside the frame, never exiting, and come back to their starting spots. Preserve the painterly brushstrokes, lighting, and facial identity. By the final frame the picture matches the opening image.
```
