# 16:9 Live-Wallpaper Image Prompt Cookbook (`image_prompt_cookbook.md`)

> Not every pretty illustration makes a good live wallpaper. A great **live-wallpaper base plate** must look breathtaking at 16:9 desktop scale **and** give the video model clear, localized, low-distortion micro-motion hooks.

---

## 1. The 5 Golden Rules for Live-Wallpaper Base Images

1. **Always 16:9 Widescreen with Breathing Room**: Place the main focal subject slightly off-center or cleanly framed with negative space (sky, dark bokeh, water, window glass) so desktop icons don't clash and particles have room to drift.
2. **Strong Directional Light (Rim Light / Chiaroscuro / Volumetric Glow)**: Backlit sunlit hair, dappled leaf shadows, glowing neon rain reflections, or moonlight mist make even 1% motion feel cinematic in 4K.
3. **Plant 2–3 Natural Micro-Motion Anchors**: Explicitly include elements that move organically on a locked camera — loose hair strands, translucent butterflies, petals, rain streaks, steam wisps, ripples, lantern glow, embers, or open expressive eyes (for one completed blink). The same plate is later locked as both the first frame and the last frame, so each anchor needs a closed path back to the position painted here. Butterflies should have room to circle inside the frame. Petals and snow should sit in the air, able to drift and return, rather than already exiting an edge.
4. **Freeze the Core Pose (Static or Semi-Static)**: Characters should rest, gaze, sit, or stand peacefully — avoid mid-jump, running, fighting, or extreme hand gestures that cause AI video warping.
5. **Clean Frame Hygiene**: Always exclude UI overlays, text, borders, watermarks, or split panels (`no text, no watermark, no frame, clean edge-to-edge 16:9 wallpaper composition`).

---

## 2. Fill-in-the-Blank Universal Image Formula

```text
[Art Style & Rendering Quality], 16:9 widescreen desktop wallpaper composition.
[Main Subject & Calm Pose — face/silhouette/architecture cleanly framed].
[Signature Lighting — warm golden rim light / dappled leaf shadows / moody neon reflections / moonlight mist].
[2–3 Micro-Motion Anchors — drifting petals / crystal butterflies / rising steam / rain puddles / glowing embers / loose wind-blown hair].
[Rich Background Depth — deep cobalt sky / dark atmospheric bokeh / misty mountains / rain-slicked street].
Ultra-detailed textures, painterly brushwork or crisp cinema grade, no text, no watermark, no borders.
```

---

## 3. 12 Curated 16:9 Static Wallpaper Templates (6 Popular Genres)

Each template below pairs 1-to-1 with its locked-camera motion prompt in [`motion_prompt_cookbook.md`](./motion_prompt_cookbook.md). Replace anything inside `[brackets]` to generate infinite variations.

### Genre A — Sunlit & Chiaroscuro Anime Portraits (Verified Flagship Style)

#### `01_sunlit_butterfly_crown` — 逆光花冠蝴蝶少女 (Flagship Verified 4K)
- **Best for**: Bright sunlit romantic anime desktop setups.
- **Image Prompt**:
```text
Exquisite high-detail painterly anime illustration in 16:9 widescreen desktop wallpaper composition. Close-up sunlit portrait of an ethereal young blonde woman with peacefully closed eyes and long delicate lashes, slightly bowed head, wearing an intricate antique gold floral crown woven into golden braids and loose glowing curls. She wears a delicate off-shoulder white lace dress, one graceful hand lightly resting near her collarbone. Radiant late-afternoon golden sunlight backlights her hair and catches translucent iridescent crystal-white butterflies hovering near her hair and foreground white wildflowers. One deep crimson blossom sits in the lower-right foreground. Background of a deep cobalt-blue sky and warm sunlit European stone palace arches on the right. Luminous translucent skin, crisp painterly brushwork, fine gold highlights, no text, no watermark, no borders.
```

#### `02_chiaroscuro_peony_blink` — 暗调繁花逆光眨眼少女 (Flagship Verified 4K)
- **Best for**: Dark-mode / OLED 4K desktops (rich deep shadows + warm glowing focal face).
- **Image Prompt**:
```text
Masterpiece chiaroscuro painterly anime portrait in 16:9 widescreen desktop wallpaper composition. Intimate close-up of an ethereal young blonde woman tilted slightly diagonally, gazing softly toward the viewer with luminous glowing amber-gold eyes. Soft golden braided hair woven with lush blush-pink peonies, deep crimson roses, and tiny white blossoms frames her face. She wears an ornate black Victorian lace choker and delicate pearl drop earrings. Dramatic warm late-afternoon dappled sunlight filters through unseen leaves across her cheek, nose bridge, and golden curls against a deep velvety espresso-black background filled with soft warm bokeh dust and two drifting soft-focus pink flower petals. Museum-grade painterly oil-and-anime brushwork, crisp eyelashes, rich contrast, no text, no watermark, no borders.
```

---

### Genre B — Ghibli / Shinkai Healing Scenery (治愈系二次元风景)

#### `03_summer_coastal_train` — 盛夏海边铁道与积雨云
- **Best for**: Clean refreshing daytime desktops with vivid blue sky and ocean sparkle.
- **Image Prompt**:
```text
Makoto Shinkai and Studio Ghibli inspired painterly anime scenery in 16:9 widescreen desktop wallpaper composition. A peaceful coastal railway crossing overlooking a sparkling turquoise summer ocean under towering luminous white cumulonimbus clouds and a deep azure sky. Lush green hillside wildflowers and tall grass frame the foreground beside a weathered yellow-and-black railway crossing gate and a vintage red-and-cream seaside train resting gently along the distant sunlit track. Crisp afternoon sunbeams glimmer across the sea surface. Rich hand-painted gouache clouds, crisp architectural lines, vibrant nostalgic summer palette, no text, no watermark.
```

#### `04_rainy_shrine_lanterns` — 雨夜神社石阶与暖光灯笼
- **Best for**: Moody atmospheric evening desktops with warm-vs-cool contrast.
- **Image Prompt**:
```text
Atmospheric painterly anime night landscape in 16:9 widescreen desktop wallpaper composition. Ancient moss-covered stone steps ascending toward a traditional wooden Japanese torii gate and mountain shrine nestled among towering cedar trees and crimson autumn maples during a gentle evening rain. Rows of glowing warm amber paper lanterns line the wet stone path, casting shimmering golden reflections across rain puddles. Soft blue-violet twilight mist lingers between the trees. Ultra-detailed wet stone textures, hand-painted anime background art, cinematic rain-soaked ambiance, no text, no watermark.
```

---

### Genre C — Cyberpunk & Neo-Tokyo Rain (赛博霓虹雨夜)

#### `05_neon_alley_noodle_shop` — 霓虹雨巷深夜拉面店
- **Best for**: Ultrawide / dark-mode gaming & coding monitors.
- **Image Prompt**:
```text
High-detail cyberpunk anime cityscape in 16:9 widescreen desktop wallpaper composition. A narrow rain-drenched Neo-Tokyo alleyway at midnight centered on a cozy glowing late-night ramen stall under a corrugated awning, wisps of warm white steam curling from the doorway into the cool blue rain. Vibrant cyan, magenta, and amber neon signs (abstract geometric and stylized glowing glyphs, no readable English text) illuminate tangled overhead cables and mirror brilliantly across wet asphalt puddles. Rich cinematic reflections, crisp painterly cyberpunk illustration style, deep shadows, no watermark, no UI.
```

#### `06_cyber_rooftop_skyline` — 赛博摩天楼雨夜天台
- **Best for**: Futuristic sci-fi desktop setups with deep perspective.
- **Image Prompt**:
```text
Cinematic sci-fi painterly anime illustration in 16:9 widescreen desktop wallpaper composition. Rear three-quarter view of a lone figure in a sleek dark techwear trench coat standing peacefully by a wet concrete rooftop railing, gazing out over a colossal rain-veiled futuristic megacity skyline. Soft holographic teal and coral light beams rise through distant low clouds while distant glowing traffic streams weave between towering skyscrapers. Rain droplets bead on the foreground railing. Moody teal-and-amber color grading, ultra-crisp 4K anime film matte painting, no text, no watermark.
```

---

### Genre D — Guofeng & Chinese Ink Aesthetics (东方古风 / 禅意水墨)

#### `07_misty_jiangnan_tea_pavilion` — 烟雨江南临水茶亭
- **Best for**: Calm minimalist study/work desktops.
- **Image Prompt**:
```text
Poetic modern Chinese ink-wash and fine-brush painterly illustration (新中式工笔水墨) in 16:9 widescreen desktop wallpaper composition. An elegant wooden waterside tea pavilion perched over a tranquil jade-green Jiangnan river wrapped in drifting silver morning mist. Delicate weeping willow branches trail softly near the still water surface. Inside the open pavilion, a celadon teapot rests on a dark rosewood table with a slender curl of warm white tea steam rising gently. Layered misty blue-green karst mountains fade gracefully into the pale parchment sky. Serene zen composition, refined mineral pigment textures, no text, no seals, no watermark.
```

#### `08_crimson_maple_swordswoman` — 红枫古寺白衣侠女
- **Best for**: Dramatic high-contrast Chinese fantasy desktops.
- **Image Prompt**:
```text
High-detail Chinese xianxia painterly anime illustration in 16:9 widescreen desktop wallpaper composition. Side-profile portrait of a serene young woman in flowing ivory silk robes with subtle silver embroidery standing beneath an ancient gnarled crimson maple tree outside a weathered mountain temple courtyard. Warm golden sunset light rims her dark hair, long silk hair ribbons, and translucent scarlet maple leaves floating gently through the air. A bronze incense burner in the misty courtyard emits a delicate thread of pale smoke. Rich painterly brushwork, dramatic gold-and-crimson atmosphere, no text, no watermark.
```

---

### Genre E — Dark Fantasy & Epic Architecture (暗黑奇幻 / 史诗建筑)

#### `09_moonlit_cathedral_embers` — 残月哥特废墟与余烬
- **Best for**: Souls-like / Elden Ring aesthetic OLED desktops.
- **Image Prompt**:
```text
Epic dark fantasy digital concept painting in 16:9 widescreen desktop wallpaper composition. Towering ruined Gothic cathedral arches silhouetted against a colossal luminous pale-gold crescent moon veiled by wisps of silver night clouds. Warm glowing golden embers drift slowly upward from an unseen brazier in the foreground stone courtyard, softly illuminating weathered statues and tattered crimson banners hanging from the broken pillars. Painterly museum-grade dark fantasy art, dramatic chiaroscuro, deep slate-blue and warm gold palette, no text, no watermark.
```

#### `10_bioluminescent_crystal_cave` — 幽蓝发光水晶森林
- **Best for**: Ethereal fantasy / ambient focus desktops.
- **Image Prompt**:
```text
Lush fantasy environment painting in 16:9 widescreen desktop wallpaper composition. A serene hidden subterranean grotto where colossal translucent sapphire-and-aqua crystals grow alongside ancient mossy roots above a mirror-like glowing turquoise pool. Delicate bioluminescent blue-white spore motes float gently through soft volumetric shafts of light filtering down from an opening far above. Intricate crystal facets, tranquil water reflections, rich painterly concept art, no text, no watermark.
```

---

### Genre F — Cozy Lo-Fi Desk & Ambient Windows (极简治愈窗景)

#### `11_lofi_rainy_window_cat` — 雨夜书桌窗台橘猫
- **Best for**: Everyday work / study / Lo-Fi Beats background desktops.
- **Image Prompt**:
```text
Warm cozy Lo-Fi anime illustration in 16:9 widescreen desktop wallpaper composition. Interior view looking toward a wide rain-streaked apartment window at dusk overlooking soft blurred city lights in the distance. A fluffy ginger cat curls peacefully on the wooden windowsill gazing out at the rain. On the warm desk beside the window sits a vintage brass lamp casting a cozy amber pool of light, a ceramic mug with gentle rising steam, potted trailing pothos plants, and a spinning wooden vinyl record player. Soft hand-painted studio anime aesthetic, ultra-cozy warm amber vs cool indigo palette, no text, no watermark.
```

#### `12_snowy_cabin_fireplace` — 雪夜木屋窗外飘雪
- **Best for**: Winter / evening cozy desktops.
- **Image Prompt**:
```text
Cozy painterly illustration in 16:9 widescreen desktop wallpaper composition. Warm timber cabin interior framed around a large frosted wooden window looking out onto a quiet moonlit pine forest during a gentle snowfall. Inside on the left, a stone hearth glows softly with warm crackling amber firelight, while a ceramic cup of hot cocoa rests on a knit blanket by the window ledge emitting a faint curl of steam. Warm honey-amber indoor glow contrasting with crisp deep cobalt winter snow outside. Rich painterly cozy textures, no text, no watermark.
```
