# Locked-Camera Micro-Motion Video Prompt Cookbook (`motion_prompt_cookbook.md`)

> The secret to **zero-artifact, seamless-looping 4K live wallpapers** in Google Flow (`Omni 1.2 Flash` / `Veo 3.1`) is restraint: **lock the camera 100%**, animate **only 2–3 natural continuous micro-motions**, and explicitly anchor the original brushwork and facial/architectural identity.

---

## 1. The 4-Block Universal Locked-Camera Formula

Whenever a user supplies **any custom image** in `inputs/`, visually inspect the image and assemble its Google Flow prompt using this exact 4-block structure:

```text
[Block 0 — Camera Lock]
Locked static tripod camera, zero camera pan, zero zoom, zero tilt, zero scene drift.

[Block 1 — Primary Living Micro-Motion (1–2 subtle natural actions)]
Describe the main gentle motion (e.g., soft breeze ruffling hair strands / one slow serene eye blink and gentle reopening / candle or lantern flame softly flickering / water surface gently rippling).

[Block 2 — Secondary Ambient Atmosphere (1–2 continuous loopable particles/light cues)]
Describe slow background/foreground ambiance (e.g., translucent butterflies fluttering gracefully / soft-focus petals or snowflakes drifting languidly / subtle volumetric sunbeams or dappled leaf shadows shifting / faint wisps of steam curling upward).

[Block 3 — Fidelity & Style Anchor]
Keep the background architecture, horizon, lighting, facial identity, and exact painterly brushwork completely stable and faithful to the first frame. Seamless tranquil live wallpaper loop.
```

---

## 2. Modular Micro-Motion Phrase Bank (Mix & Match for Any Image)

| Visual Element in Image | Copy-Paste Safe Micro-Motion Phrase |
| :--- | :--- |
| **Loose Hair & Ribbons** | `A gentle warm breeze softly ruffles loose hair strands, braids, and delicate silk ribbons in slow natural waves` |
| **Natural Eye Blink** | `She gazes softly, then slowly closes her eyes in a serene lingering blink and gently opens them again, keeping her facial expression and gaze calm` |
| **Butterflies / Fireflies** | `Two or three translucent iridescent butterflies flutter gracefully and unhurriedly through the sunlit air` |
| **Petals / Leaves / Snow** | `A few soft-focus pink petals (or crimson maple leaves / fine snowflakes) drift languidly across the frame` |
| **Rain & Puddles** | `Fine gentle rain streaks fall steadily while tiny concentric ripples shimmer across the wet puddles below` |
| **Water / Ocean Reflections** | `Gentle sunlit ripples and sparkling light reflections shimmer smoothly across the calm water surface` |
| **Steam / Mist / Incense** | `Slender wisps of pale warm steam (or silver morning mist) curl lazily upward and dissolve into the air` |
| **Neon / Lanterns / Firelight** | `Warm lantern glow (or distant neon signs / hearth firelight) breathes and flickers subtly, casting soft shifting reflections` |
| **Clouds & Dappled Light** | `Dappled leafy sunlight shifts imperceptibly across the subject while high clouds drift barely noticeably across the sky` |
| **Embers / Spore Motes** | `Tiny glowing golden embers (or bioluminescent dust motes) float lazily upward through the dark shadowed air` |

### Anti-Drift Negative Rules (NEVER Put These in Live Wallpaper Prompts)
- Avoid `camera pans`, `slow push-in`, `zoom out`, `dolly`, `orbit`, `handheld` — **any camera motion creates a jarring jump cut on loop!**
- Avoid `turns head suddenly`, `walks away`, `runs`, `jumps`, `dramatic windstorm`, `explosion` — causes face/hand warping and breaks loop continuity.
- Avoid requesting new characters or major objects that do not exist in the start frame.

---

## 3. 12 Ready-to-Run Locked-Camera Video Prompts (Paired 1-to-1 with `image_prompt_cookbook.md`)

### Genre A — Sunlit & Chiaroscuro Anime Portraits (Verified Flagship Style)

#### `01_sunlit_butterfly_crown` — 逆光花冠蝴蝶少女 (Verified 4K Master)
```text
Locked static camera, zero camera pan or zoom. Ethereal sunlit anime live wallpaper loop. A gentle warm afternoon breeze softly ruffles the blonde woman's golden braided hair, loose sunlit curls, and white lace shoulder straps while her eyes remain peacefully closed. Two or three translucent iridescent crystal-white butterflies flutter gracefully and slowly through the golden sunlit air around her hair and wildflowers. Subtle shimmering light sparkles across her antique gold floral crown and foreground white blossoms. Keep the deep cobalt sky, stone palace arch, and painterly anime illustration style completely stable and faithful to the first frame.
```

#### `02_chiaroscuro_peony_blink` — 暗调繁花逆光眨眼少女 (Verified 4K Master)
```text
Locked static camera, zero camera movement. Intimate chiaroscuro painterly anime live wallpaper loop. The young blonde woman gazes softly through warm dappled late-afternoon sunlight, then slowly closes her eyes in a serene, lingering blink and gently opens them again to reveal her luminous glowing amber-gold eyes. Soft strands of golden hair around her cheeks and the pink peonies and crimson roses woven into her hair sway imperceptibly in a warm breeze. Dappled leafy sunlight shifts very subtly across her cheek while two tiny soft-focus pink flower petals drift languidly across the dark shadowed air. Preserve exact painterly brushstrokes, lighting, and facial identity of the first frame.
```

---

### Genre B — Ghibli / Shinkai Healing Scenery

#### `03_summer_coastal_train` — 盛夏海边铁道与积雨云
```text
Locked static tripod camera, zero camera pan or zoom. Tranquil anime scenery live wallpaper loop. A gentle summer ocean breeze sends soft ripples through the foreground green grass and wildflowers while bright sunlight shimmers continuously across the sparkling turquoise sea surface. Towering white cumulonimbus clouds drift almost imperceptibly across the deep blue sky, and subtle sunlit haze glimmers near the distant coastal track. Keep the railway crossing gate, horizon, train, and crisp hand-painted anime style completely steady and faithful to the first frame.
```

#### `04_rainy_shrine_lanterns` — 雨夜神社石阶与暖光灯笼
```text
Locked static tripod camera, zero camera movement. Atmospheric rainy night anime live wallpaper loop. Soft steady rain streaks fall quietly through the warm glow of the paper lanterns lining the wet stone steps, creating tiny shimmering ripples across the rain puddles and glistening wet stone surfaces. Warm amber candlelight flickers gently inside the lanterns while faint blue-violet mountain mist drifts slowly between the distant cedar trees and slightly trembling crimson maple leaves. Preserve the torii gate, stone steps, and painterly anime background art completely faithful to the first frame.
```

---

### Genre C — Cyberpunk & Neo-Tokyo Rain

#### `05_neon_alley_noodle_shop` — 霓虹雨巷深夜拉面店
```text
Locked static tripod camera, zero camera pan or zoom. Moody cyberpunk anime live wallpaper loop. Fine midnight rain falls continuously down the neon-lit alleyway, sending subtle ripples across the glowing magenta and cyan puddle reflections on the wet asphalt. Warm white steam curls lazily out from beneath the glowing ramen stall awning into the cool night air, while one distant neon sign hums with a gentle subtle flicker. Keep all buildings, cables, awning geometry, and crisp painterly cyberpunk artwork completely stable and faithful to the first frame.
```

#### `06_cyber_rooftop_skyline` — 赛博摩天楼雨夜天台
```text
Locked static tripod camera, zero camera movement. Cinematic sci-fi anime live wallpaper loop. A cool high-altitude breeze softly ripples the hem of the lone figure's dark trench coat and loose hair while fine rain drifts past the wet rooftop railing. In the distant futuristic skyline, soft teal and coral holographic light beams shimmer subtly through drifting low clouds and tiny glowing points of distant traffic move smoothly along far skyways. Preserve the figure's calm silhouette, skyscraper architecture, and crisp matte-painting style completely faithful to the first frame.
```

---

### Genre D — Guofeng & Chinese Ink Aesthetics

#### `07_misty_jiangnan_tea_pavilion` — 烟雨江南临水茶亭
```text
Locked static tripod camera, zero camera pan or zoom. Serene Chinese ink-wash live wallpaper loop. Gossamer silver morning mist drifts slowly across the tranquil jade river while slender weeping willow branches sway delicately over the water, sending faint soft ripples across the reflections. Inside the wooden pavilion, a thin graceful thread of warm white steam curls upward from the celadon teapot and dissipates softly. Keep the wooden pavilion, distant misty karst mountains, and delicate mineral-pigment ink brushwork completely stable and faithful to the first frame.
```

#### `08_crimson_maple_swordswoman` — 红枫古寺白衣侠女
```text
Locked static tripod camera, zero camera movement. Poetic xianxia painterly anime live wallpaper loop. A gentle autumn sunset breeze softly lifts the ivory silk sleeves, long dark hair strands, and silver-embroidered hair ribbons of the calm swordswoman while her posture remains serene and unmoving. Translucent crimson maple leaves drift languidly through the warm golden rim light, and a delicate ribbon of pale incense smoke rises smoothly from the bronze courtyard burner. Preserve her exact profile, maple trunk, temple courtyard, and painterly brushwork faithful to the first frame.
```

---

### Genre E — Dark Fantasy & Epic Architecture

#### `09_moonlit_cathedral_embers` — 残月哥特废墟与余烬
```text
Locked static tripod camera, zero camera pan or zoom. Atmospheric dark fantasy live wallpaper loop. Tiny luminous golden embers float slowly and continuously upward through the shadowed stone courtyard while wisps of pale silver night cloud drift gently across the colossal crescent moon. Tattered crimson banners hanging from the ruined Gothic pillars sway softly in a cool night draft, and subtle warm firelight flickers faintly along the lower stonework. Keep the cathedral arches, statues, moon position, and painterly dark-fantasy brushwork completely steady and faithful to the first frame.
```

#### `10_bioluminescent_crystal_cave` — 幽蓝发光水晶森林
```text
Locked static tripod camera, zero camera movement. Ethereal fantasy grotto live wallpaper loop. Tiny glowing aqua-white bioluminescent spores drift lazily upward through soft volumetric light beams while gentle subtle ripples shimmer across the mirror-like turquoise pool reflecting the towering sapphire crystals. Faint crystalline light pulses breathe imperceptibly across the crystal facets and mossy hanging vines. Keep all crystal formations, cavern walls, and painterly concept-art textures completely stable and faithful to the first frame.
```

---

### Genre F — Cozy Lo-Fi Desk & Ambient Windows

#### `11_lofi_rainy_window_cat` — 雨夜书桌窗台橘猫
```text
Locked static tripod camera, zero camera pan or zoom. Cozy Lo-Fi anime live wallpaper loop. Gentle evening rain beads and trickles slowly down the wide windowpane against softly glowing blurred city lights outside. On the wooden windowsill, the curled ginger cat breathes peacefully with a tiny relaxed twitch of its ear and slow sway of its tail tip. Inside, slender wisps of warm steam rise lazily from the ceramic mug beside the softly glowing brass desk lamp while the wooden vinyl record spins smoothly at a steady slow pace. Keep the room layout, plants, and warm hand-painted Lo-Fi art style completely faithful to the first frame.
```

#### `12_snowy_cabin_fireplace` — 雪夜木屋窗外飘雪
```text
Locked static tripod camera, zero camera movement. Warm winter cabin live wallpaper loop. Soft white snowflakes drift gently and diagonally past the frosted wooden window into the quiet moonlit pine forest outside. Inside the cabin, warm golden firelight from the stone hearth flickers softly across the timber walls and knit blanket, while a delicate wisp of steam curls upward from the cup of hot cocoa resting by the window ledge. Keep the window frame, forest silhouettes, cabin interior, and cozy painterly textures completely stable and faithful to the first frame.
```
