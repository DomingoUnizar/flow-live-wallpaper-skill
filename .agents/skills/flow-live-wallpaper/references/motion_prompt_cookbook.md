# Locked-Camera Micro-Motion Video Prompt Cookbook (`motion_prompt_cookbook.md`)

> These prompts are for Google Flow **Frames to Video** with the **same still in both `+ Add start frame` and `+ Add end frame`**. Veo 3.1 Lite lists that feature as **Frames to Video: First and last**. The clip is generated so it already begins and ends on that image.
>
> The loop is made by that shared frame, plus motion that travels a **closed path** and is home again on the last frame. A later FFmpeg crossfade (`xfade`) blends two different moments: butterflies, petals, leaves, and snow are drawn twice, semi-transparent, at the seam. Treat `xfade` as a last resort for an almost still picture, not as the way to hide a subject that left the frame.

The craft rules that still hold: **lock the camera**, animate **only 2–3** gentle motions, and anchor the original brushwork and the face or the architecture.

---

## 1. The Locked-Camera Formula (Camera Lock + Motion + Return)

Whenever a user supplies **any custom image** in `inputs/`, inspect it and assemble the Flow prompt in this order:

```text
[Block 0 — Camera Lock]
Locked static tripod camera, zero camera pan, zero zoom, zero tilt, zero scene drift.

[Block 1 — Primary Living Micro-Motion (1–2 actions that finish where they started)]
One gentle action that is complete by the end. A blink starts and ends in the same eye state as the still. Hair, sleeves, and ribbons sway and settle back to their painted positions. The pose itself stays put.

[Block 2 — Ambient Motion on a Closed Path (1–2 cues that stay inside the frame)]
Butterflies circle and glide back to their starting spots. Petals, leaves, and snowflakes drift inside the frame and return. Steam, mist, embers, and light pulses re-form into the opening pattern. Nothing new enters, and nothing leaves for good.

[Block 3 — Fidelity Anchor]
Keep the background, horizon, lighting, facial or architectural identity, and painterly brushwork stable and faithful to the first frame.

[Block 4 — Shared End Frame]
The same image is the last frame. By the final frame every moving element is back in its opening position and the picture matches the opening image.
```

---

## 2. Modular Micro-Motion Phrase Bank

Each phrase is a closed path. Copy it, then keep Block 4 so the model is told the end frame is the same picture.

| Visual Element in Image | Copy-Paste Phrase |
| :--- | :--- |
| **Loose Hair & Ribbons** | `A gentle breeze ruffles loose hair, braids, and silk ribbons, then lets them settle back to their exact starting positions` |
| **Natural Eye Blink** | `The eyes begin as they are painted, close in one slow serene blink, and open again so they finish in that same state` |
| **Butterflies / Fireflies** | `Two or three translucent butterflies circle slowly inside the frame, never flying out, and glide back to their exact starting positions` |
| **Petals / Leaves / Snow** | `A few petals (or maple leaves, or snowflakes) drift in a small closed loop inside the frame and return to their starting spots` |
| **Rain & Puddles** | `Rain streaks already in the frame recycle in place, and the puddle ripples pulse and settle back to the opening reflections` |
| **Water / Ocean Reflections** | `Sunlit ripples shimmer across the water and the highlight pattern settles back to the opening arrangement` |
| **Steam / Mist / Incense** | `A slender wisp of steam (or mist, or incense) curls upward and eases back into the same opening plume` |
| **Neon / Lanterns / Firelight** | `Lantern glow (or a neon sign, or hearth firelight) breathes brighter and returns to its opening brightness and reflections` |
| **Clouds & Dappled Light** | `Dappled light shifts slightly across the subject and high clouds drift a short way, then both return to their opening positions` |
| **Embers / Spore Motes** | `Glowing embers (or bioluminescent spores) rise a short distance inside the frame and the same pattern returns to its opening arrangement` |

### Keep These Out of the Prompt
- Camera moves: `pan`, `push-in`, `zoom`, `dolly`, `orbit`, `handheld`. Any of them makes the end frame, which is the original still, fight the shot.
- One-way action: `walks away`, `runs`, `turns their head and holds it`, `flies out of frame`, `petals blow away`, `snow piles up`, `traffic crosses and exits`. The end frame still shows the opening picture, so the model smears or snaps.
- A blink that is still closed at the end when the still shows open eyes, or a blink that starts when the still shows closed eyes.
- New characters or objects that are not in the still.
- A plan to repair an exit with an FFmpeg crossfade. `xfade` ghosts whatever is moving at the join. Butterflies and petals show the ghosting most clearly.

---

## 3. 12 Ready-to-Run Prompts (Paired 1-to-1 with `image_prompt_cookbook.md`)

Each prompt assumes the paired still is loaded in **both** frame slots.

### Genre A — Sunlit & Chiaroscuro Anime Portraits

#### `01_sunlit_butterfly_crown` — 逆光花冠蝴蝶少女
```text
Locked static camera, zero camera pan or zoom. Ethereal sunlit anime live wallpaper. The same image is the first frame and the last frame. A gentle warm breeze ruffles the blonde woman's golden braids, loose curls, and white lace shoulder straps, then lets them settle back to their exact starting positions. Her eyes stay peacefully closed the whole time. Two or three translucent iridescent crystal-white butterflies circle slowly around her hair and wildflowers, never leaving the frame, and glide back to their exact starting positions. Light on her antique gold floral crown and the foreground white blossoms shimmers and returns to the opening sparkle. Keep the deep cobalt sky, stone palace arch, and painterly anime style stable. By the final frame the picture matches the opening image.
```

#### `02_chiaroscuro_peony_blink` — 暗调繁花逆光眨眼少女
```text
Locked static camera, zero camera movement. Intimate chiaroscuro painterly anime live wallpaper. The same image is the first frame and the last frame. The young blonde woman begins with open luminous amber-gold eyes, slowly closes them in one serene blink, and opens them again so her eyes finish exactly as they began. Soft hair at her cheeks and the pink peonies and crimson roses woven into her hair sway in a warm breeze and settle back to their opening positions. Dappled sunlight shifts slightly across her cheek and returns. Two tiny soft-focus pink petals drift in a small closed loop inside the frame, never exiting, and come back to their starting spots. Preserve the painterly brushstrokes, lighting, and facial identity. By the final frame the picture matches the opening image.
```

---

### Genre B — Ghibli / Shinkai Healing Scenery

#### `03_summer_coastal_train` — 盛夏海边铁道与积雨云
```text
Locked static tripod camera, zero camera pan or zoom. Tranquil anime scenery live wallpaper. The same image is the first frame and the last frame. A summer breeze bends the foreground grass and wildflowers in a slow sway that returns them to their opening pose. Sunlight shimmers across the turquoise sea and the sparkle pattern settles back to the opening arrangement. The towering white clouds drift only a short distance and ease back to their opening positions above the horizon. No new objects enter or leave. Keep the railway crossing gate, horizon, train, and hand-painted style steady. By the final frame the picture matches the opening image.
```

#### `04_rainy_shrine_lanterns` — 雨夜神社石阶与暖光灯笼
```text
Locked static tripod camera, zero camera movement. Atmospheric rainy night anime live wallpaper. The same image is the first frame and the last frame. Rain streaks already in the frame drift and recycle inside the shot, and the puddle ripples pulse and return to the opening reflections on the wet stone. Warm amber flames inside the paper lanterns flicker and settle back to the opening glow. Crimson maple leaves tremble in place without detaching or leaving the frame. Distant blue-violet mist drifts slightly and returns. Preserve the torii gate, stone steps, and painterly background. By the final frame the picture matches the opening image.
```

---

### Genre C — Cyberpunk & Neo-Tokyo Rain

#### `05_neon_alley_noodle_shop` — 霓虹雨巷深夜拉面店
```text
Locked static tripod camera, zero camera pan or zoom. Moody cyberpunk anime live wallpaper. The same image is the first frame and the last frame. Fine rain already falling in the alley recycles within the frame, and the magenta and cyan puddle reflections ripple and return to the opening pattern. Warm steam curls up from the ramen stall, thins, and re-forms into the same opening wisp. One neon sign flickers subtly and returns to its opening brightness. No new signs, people, or vehicles enter. Keep the buildings, cables, awning geometry, and painterly artwork stable. By the final frame the picture matches the opening image.
```

#### `06_cyber_rooftop_skyline` — 赛博摩天楼雨夜天台
```text
Locked static tripod camera, zero camera movement. Cinematic sci-fi anime live wallpaper. The same image is the first frame and the last frame. A cool breeze lifts the hem of the lone figure's dark trench coat and loose hair, then lets them fall back to the exact opening silhouette. The figure does not walk, turn, or leave. Fine rain drifts inside the frame and the wet railing returns to its opening sheen. Distant holographic beams and skyway lights pulse gently in place. Low clouds drift slightly and return. Preserve the skyline architecture and matte-painting style. By the final frame the picture matches the opening image.
```

---

### Genre D — Guofeng & Chinese Ink Aesthetics

#### `07_misty_jiangnan_tea_pavilion` — 烟雨江南临水茶亭
```text
Locked static tripod camera, zero camera pan or zoom. Serene Chinese ink-wash live wallpaper. The same image is the first frame and the last frame. Silver morning mist drifts a short way across the jade river and thins back to the opening veil. Weeping willow branches sway over the water and return to their opening curve, and the ripples they raise settle back into the opening reflection. A thin thread of steam rises from the celadon teapot and curls back into the same opening wisp. Keep the wooden pavilion, distant karst mountains, and ink brushwork stable. By the final frame the picture matches the opening image.
```

#### `08_crimson_maple_swordswoman` — 红枫古寺白衣侠女
```text
Locked static tripod camera, zero camera movement. Poetic xianxia painterly anime live wallpaper. The same image is the first frame and the last frame. A gentle breeze lifts the swordswoman's ivory sleeves, long dark hair, and silver hair ribbons, then lets them settle back to their exact opening drape. Her pose and profile stay still. Crimson maple leaves circle slowly inside the frame, never blowing away, and return to their starting positions. A ribbon of incense rises from the bronze burner and eases back to the opening plume. Preserve the maple trunk, temple courtyard, and painterly brushwork. By the final frame the picture matches the opening image.
```

---

### Genre E — Dark Fantasy & Epic Architecture

#### `09_moonlit_cathedral_embers` — 残月哥特废墟与余烬
```text
Locked static tripod camera, zero camera pan or zoom. Atmospheric dark fantasy live wallpaper. The same image is the first frame and the last frame. Golden embers already in the courtyard rise a short distance and the same glow pattern returns to its opening arrangement, staying inside the frame. Pale clouds drift slightly across the crescent moon and return, leaving the moon unmoved. Tattered crimson banners sway and settle back to their opening hang. Warm firelight along the lower stonework flickers and returns to the opening brightness. Keep the cathedral arches, statues, and painterly brushwork steady. By the final frame the picture matches the opening image.
```

#### `10_bioluminescent_crystal_cave` — 幽蓝发光水晶森林
```text
Locked static tripod camera, zero camera movement. Ethereal fantasy grotto live wallpaper. The same image is the first frame and the last frame. Tiny bioluminescent spores drift in a slow closed loop through the light beams, never leaving the cavern, and return to their opening positions. Gentle ripples cross the turquoise pool and the surface settles back to the opening mirror reflection. Crystalline light pulses brighter, then returns to the opening glow on the same facets. Keep the crystal formations, cavern walls, and textures stable. By the final frame the picture matches the opening image.
```

---

### Genre F — Cozy Lo-Fi Desk & Ambient Windows

#### `11_lofi_rainy_window_cat` — 雨夜书桌窗台橘猫
```text
Locked static tripod camera, zero camera pan or zoom. Cozy Lo-Fi anime live wallpaper. The same image is the first frame and the last frame. Rain beads already on the window swell and trickle a short way, then those same beads are back in their opening places. The curled ginger cat breathes, gives one tiny ear twitch and a slow sway of its tail tip, and returns to the exact resting pose. Steam rises from the ceramic mug and curls back into the opening wisp. The vinyl record completes exactly one slow revolution so the label finishes at its starting angle. Keep the room layout, plants, and hand-painted Lo-Fi style faithful. By the final frame the picture matches the opening image.
```

#### `12_snowy_cabin_fireplace` — 雪夜木屋窗外飘雪
```text
Locked static tripod camera, zero camera movement. Warm winter cabin live wallpaper. The same image is the first frame and the last frame. Snowflakes already outside the window drift in a closed loop and return to their opening positions, without falling out of frame or piling up. Hearth firelight flickers across the timber walls and knit blanket and returns to the opening glow. A wisp of steam from the hot cocoa curls upward and settles back to the opening thread. Keep the window frame, forest silhouettes, cabin interior, and cozy textures stable. By the final frame the picture matches the opening image.
```
