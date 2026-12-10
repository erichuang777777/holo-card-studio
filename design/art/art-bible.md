# Art Bible: 乳醫無雙 (Breast Center Musou)

> **Status**: Draft
> **Owned By**: art-director
> **Last Updated**: 2026-12-10
> **Art Director Sign-Off (AD-ART-BIBLE)**: SKIPPED 2026-12-10 — lean mode

`/art-bible` writes these nine sections in this order and replaces each
section's `[To be designed]` line as that section is approved. A section still
holding its placeholder is incomplete; a later run fills only those.

## 1. Visual Identity Statement

**Rule: One team, many lights.** You can tell which doctor it is from the colour of their light before you see their face. Each specialty owns exactly one accent hue, and no one else uses it. The light is medicine at work: clean, aimed and precise. Murk belongs only to the disease.

**Supporting principles**

1. **Hue = specialty.** When the colour of any effect, trail, HUD element or splash is unclear, use the owning doctor's specialty accent (surgery: neon green). Anything shared stays neutral: navy, white, silver.
   *Design test:* if a frame of effects shown without the character still tells you which doctor made it, it passes.
   *Serves:* the brief's Question (players remember who the doctor is and what they do).
2. **Shared chassis.** When a new doctor's design is unclear, keep the SURGEON template (navy long tunic with a high collar, white and silver plates, black undersuit, MED cross, a drone pair) and change only the accent hue, the signature instrument and the drone shape.
   *Design test:* lined up in silhouette, the doctors read as one team and every one of them is still distinct.
   *Serves:* who it's for (one team on the patient's side, not a random cast).
3. **Precision, never gore** (from direction A). When it is unclear how big an effect should be, or what a hit leaves behind, choose the thinner, sharper and shorter version: a scalpel line, not an explosion. A hit dissolves into light motes or a fading scan line, never fluid, wounds or scorch.
   *Design test:* a patient could watch it with their family.
   *Serves:* who it's for (patients and families must never feel afraid).
4. **Hero light, disease shadow** (from direction B). When a value is unclear, push heroes and allies toward light values with rim light, and the cancer army toward low-to-mid violet-magenta. Every KO and every Musou leaves the scene a little brighter than before.
   *Design test:* a greyscale screenshot still separates hero from crowd.
   *Serves:* the pitch (one hero against a crowd reads instantly) and "life still fights".

**Effects language in one line:** one shared effects kit (slash, spark, ring, Musou) tinted per specialty; hairline trails, short bright flashes, scan and laminar-light sweeps; hits break the cancer's purple apart into light.

**Hue rule carried to Section 4:** violet and pink/magenta are reserved for the cancer army and are never a specialty accent.

## 2. Mood & Atmosphere

States are told apart by **value and saturation first, hue second**. The hospital is always bright; only the disease is murky (Principle 4).

| State | Emotional target | Lighting | Descriptors | Energy | Mood carrier |
|---|---|---|---|---|---|
| Title / select | Proud introduction: "meet your doctor" | Studio three-point light on a deep navy void; cool white key from front-left; rim light in the specialty hue; high contrast | poised, polished, heroic, quiet | Low-mid | A floor ring in the specialty hue under the plinth |
| Exploration / crowd | Confident momentum | Map daylight (≈5,500 K), high sun, soft shadows, medium contrast | bright, open, brisk, clean | High | Bright floors against low-value purple masses: the crowd reads as shadow being pushed back |
| Officer duel | Focused tension | Same daylight; vignette and contrast up, background desaturated ≈20 %; only the specialty hue and magenta stay fully saturated | tight, charged, deliberate | Peak, held | The officer's magenta seams pulsing against the hero's hue |
| Musou (≈3 s) | Release: "the team's light" | World drops to navy silhouette, the specialty hue floods the frame, then a white flash; highest bloom | blazing, decisive, cinematic | Maximum | The cut-in splash art framed by hairline arcs in the specialty hue |
| Victory | Relief and gratitude | Exposure up one step, warm white-gold grade, soft bloom | luminous, warm, calm, earned | Settling | Light motes rising from the floor |
| Defeat | Resolve, never dread | Cool dusk grade, desaturated ≈40 %, low contrast; no black crush, no red | hushed, gentle, patient | Low | The hero's accent dims to one slow heartbeat pulse |
| Dialogue / education | Clear, kind attention | Scene blurred and dimmed ≈40 %; the card evenly lit | still, legible, warm | Minimal | An ivory card with a thin edge in the specialty hue |

**Areas of the hospital map**
- **Plaza:** open daylight ≈5,500 K, warm bounce light off the brick, dappled tree shadow.
- **Lobby:** ≈4,000 K, warm wood under teal-white ceiling panels, medium-low contrast, welcoming.
- **Mammography suite:** ≈4,200 K, diffuse soft-box light with almost no shadow; the lowest contrast on the map and the calmest room.
- **Operating centre:** ≈6,500 K, the coolest and most contrasty area; overhead laminar light bars throw crisp downward light.
- **Pathology / wards:** pathology neutral ≈5,000 K with point-lit microscope stations; the wards drop to ≈3,500 K bedside warmth.

## 3. Shape Language

**Silhouette rule:** every archetype reads at 32 px tall, filled black, by **one trait**.
- **Doctor hero:** a tall A-line long tunic with a high collar, and the **floating drone pair** at head height.
- **Ally staff:** shorter and rounder (0.9× scale) with a flat surgical-cap top; no drones, no long tunic.
- **Cancer grunt:** an **oversized, lopsided cell head** behind a flat white mask.
- **Cancer officer:** a **crown of spikes** and a cape, at 1.2× scale.

**Hero vs supporting shapes:** the hero alone gets fine voxels, the specialty rim light and the brightest value. Crowds use coarse voxels and mid-low values. Allies are neutral navy, white and silver and **never wear a specialty hue** (the current green `shu` ally army is to be recoloured neutral).

**Environment geometry:** orthogonal: clean bevelled boxes and long horizontals (counters, laminar bars, bed rows) that read as order and care. The plaza's arches are the only built curves. Rounded, lumpy forms in the world belong to the cancer.

**UI shape grammar:** rectangular panels with 45° chamfered corners (echoing the armour plates) and 1–2 px hairline borders. Circles are reserved for the Musou gauge and target rings. Enemy officer nameplates get one irregular, bulging edge.

**Effects shapes:** heroes use thin, straight or perfectly curved, short-lived shapes; the cancer uses heavy, lumpy, branching ones. Each specialty also owns a motif, which doubles as its colourblind backup (Section 4).

| Owner | Trails and arcs | Sparks and impacts | Rings |
|---|---|---|---|
| Breast surgery | Hairline blade arcs | Short straight slivers | Thin crisp ring |
| Plastic and reconstructive | Flowing ribbon curves | Stitch dashes | Double ring |
| Medical oncology | Pulse waves | Round motes in clusters of three | Expanding ripple |
| Radiation oncology | Converging straight beams | Pinpoint flare | Crosshair ring |
| Radiology / imaging | Horizontal scan-line sweep | Grid flicker | Square scan frame |
| Pathology | Hex-lattice snapshots | Reticle ticks | Hex ring |
| Cancer | Lumpy blob trails, branching tendrils | Irregular cell bubbles | Wobbling, uneven ring |

## 4. Color System

**Primary palette**

| Colour | Hex | Meaning |
|---|---|---|
| Team Navy | `#1f2a52` | The shared chassis: one team; the UI base |
| Plate White | `#eef0f2` | Hero armour, clinical light, healing |
| Silver | `#a6b0bc` | Neutral metal, allies, UI lines |
| Daylight | `#e8f4ff` | Environment and rim light |
| Brick | `#9a4a36` | The real campus: warm, grounded, low saturation, never read as danger |
| Cancer Violet | `#5e3a6e` | The disease's bodies, low-to-mid value |
| Cancer Magenta | `#ff4ad0` | The disease's glow, seams and telegraphs |

**Specialty hues.** Each is exclusive. Excluded for every specialty: violet (≈260–300°), magenta/pink (≈300–345°), danger red and Team Navy.

| Specialty | Hex | Hue | Why |
|---|---|---|---|
| Breast surgery | `#3dff8a` | 145° | Locked (SURGEON sheet) |
| Plastic and reconstructive | `#ffc23a` | 42° | Gold: repair, restoration |
| Medical oncology | `#ff8a2e` | 26° | Warm systemic therapy |
| Radiation oncology | `#2ee8ff` | 187° | A precise beam |
| Radiology / imaging | `#3f8cff` | 217° | Scan light |
| Pathology | `#c6ff3a` | 78° | Slide light, away from the stain pink the cancer owns |
| Nursing / case management | neutral white + cross | – | Recommended neutral: its natural teal (`#1fd1b0`, 169°) crowds green and cyan |

**Semantic colours**
- **Damage dealt:** a white-hot core with an edge in the specialty hue. No red, no fluid.
- **Damage taken / low HP:** `#ff3b30`, the only red, used on the hero's HP alone.
- **Heal:** near-white `#f0fff8` with a cross shape, drifting upward.
- **Danger telegraph:** Cancer Magenta: the threat always looks like the disease.
- **Reward:** warm-ivory light `#fff0b8` with a star shape, pulled toward the player. Reward is light, not gold (gold belongs to plastic surgery).
- **Education info:** ivory card `#f4f1e8`, navy text, an "i" icon. Neutral, because education belongs to the whole team.

**Area colour temperature:** as Section 2: plaza and lobby lean warm, the operating centre is the coolest, the wards the warmest. Specialty and cancer hues never appear in the environment, except on the cancer's own props.

**Mammography suite:** soft without pink: peach-ivory `#f3e2d2`, pale sage `#c9d8c4`, warm white, diffuse light. Surface hues stay within 20–60° (never below 15°) at ≤25 % saturation; the sage keeps the peach from drifting toward pink.

**UI palette:** navy panels at 85 % opacity, white text, silver hairlines. Hero elements (Musou gauge, accents) take the current doctor's hue; enemy bars are magenta. The UI is flat (no bloom, no gradients) except the Musou gauge's glow.

**Colourblind safety**

| Pair that can fail | Condition | Backup |
|---|---|---|
| Surgery green vs low-HP red | Protan, deutan | Red only on the HP bar, with a pulsing vignette and heartbeat motion; green never on HP |
| Radiology azure vs Cancer Violet | Protan, deutan | Value (bright azure vs low-mid violet) and shape (straight scans vs lumps) |
| Surgery green vs pathology chartreuse vs plastic gold | Deutan | Per-specialty effect motif (blade, hex, ribbon) and drone shape |
| Medical oncology orange vs low-HP red | Protan | Red stays on the HP bar; orange carries the ripple motif |
| Cyan vs teal vs green | Tritan | Beam, cross and blade motifs (why nursing stays neutral) |
| Danger magenta vs Cancer Violet | All | Telegraphs flash and use a ring shape; bodies are steady |
| Heal vs reward | All | A cross rising vs a star pulled toward the player |
| Any hero vs crowd | All | Section 1's greyscale test: heroes light, the cancer low-to-mid |

## 5. Character Design Direction

**Player archetype: the armoured doctor.** Every doctor is built on the SURGEON chassis (Section 1, principle 2): navy long tunic with a high collar and short sleeves, white plates with silver trim on shoulders, forearms, thighs and shins, black undersuit and gloves, MED cross on the left shoulder, an instrument belt, a back module, and a pair of floating drones. Only three things change per doctor:
1. **Accent hue** (Section 4 table): every glow line, drone LED, blade, trail and rim light.
2. **Signature instrument** pair, drawn from the specialty's real tools and named after them: surgery = plasma scalpel + ultrasonic shears; reconstruction = suture needle-blade + mesh shield; medical oncology = infusion lance + dosing drone ring; radiation oncology = collimator gauntlet beam; radiology = scan staff + probe; pathology = microtome blade + slide lens. *(proposals; each needs the doctor's approval)*
3. **Drone shape**, echoing the Section 3 motif: ring (surgery), petal pair (reconstruction), orb cluster (medical oncology), collimator box (radiation), scan bar (radiology), hex lens (pathology).

The face is the doctor's own, kept recognisable: real hairstyle and glasses, a calm, confident expression. No helmets or visors that hide the face; at most a clear chin guard.

**Telling sides apart at a glance** (with Section 3's silhouette traits)
- **Hero:** fine voxels, brightest value, the only specialty rim light and drones.
- **Allies (nurses, staff):** neutral navy/white/silver, flat cap, no drones, no hue, 0.9× scale.
- **Cancer grunts:** coarse voxels, violet bodies, white faceless masks, magenta slit eyes, lumpy heads.
- **Cancer officers:** 1.2× scale, crown of spikes, cape, brighter magenta seams; each officer's name is its behaviour (沉默者 silent, 擴散者 spreading, 偽裝者 mimicking, 潛行者 stalking) and its single extra trait shows it: no mouth / branching tendrils / a mask that shifts to a hero's face shape / a low crouch with a long shadow.
- **Never:** gore, wounds, fluids, anatomy or cell imagery that looks clinical; the cancer stays eerie, never disgusting (principle 3).

**Pose and expression:** heroic and slightly exaggerated in the anime-intro sense (wide stance, weapon presented, drones framing the head) for showcase, cut-ins and victory; grounded and economical in combat (short, precise strikes rather than flailing). Faces stay composed even in Musou: determination, never rage.

**LOD philosophy:** at the battle camera (≈6–10 m) only the silhouette, the hue and the drones must survive; panel lines and badges may vanish. Fine detail (MED cross, emblem, belt canisters, face) is for the character viewer at 1–2 m and for the 2D art. The 2D splash art carries likeness and polish; the voxel model carries identity and motion.

## 6. Environment Design Language

**Architecture:** the real hospital, slightly idealised: a red-brick façade with arched windows and a portico (the campus's history and trust), opening into modern, clean interiors: teal-white walls, warm wood in public areas, stainless and laminar light in clinical areas. The progression plaza → lobby → imaging → operating centre → pathology and wards follows a patient's journey; each step is one of the Center's real services.

**Texture philosophy:** stylised voxel, no image textures. Colour comes from per-voxel palette colour, a faint ±1 shade "weave" noise for fabric and floors, and baked ambient occlusion from the voxel mesher. Materials are read by value and roughness, not texture detail: matte painted walls, soft wood, low-roughness steel and glass. This keeps the environment quieter than the characters, so hero silhouettes and hues read on top.

**Prop density per area type**
- **Plaza:** sparse; open ground for crowd fights; trees, benches, lamps and one ambulance at the edges.
- **Lobby and corridors:** medium; seating rows, reception, signage, pillars, kept to the walls so the centre stays a fighting lane.
- **Clinical rooms (mammography, OR, pathology):** dense at the room's centre piece (the mammography unit, the operating table under its lights, microscope benches), sparse around it: one hero object per room, recognisable to anyone who has been there.
- **Wards:** rhythmic: repeated beds with curtains, a nurses' station.

**Environmental storytelling without text**
- Each room's hero object teaches what the service is: the mammography unit, the operating table and lamps, the microscopes.
- Cleanliness signals care: no clutter, no grime, nothing broken, ever. The cancer never damages the hospital; it only occupies it, and victory clears its purple from the floor.
- Wayfinding colour strips on the walls (teal band) and floor arrows lead toward the next area, as in the real building.
- Banners on the portico carry the Center's name and the seal 仁心.
- Privacy: no readable patient names, screens or charts anywhere in the set.

## 7. UI/HUD Visual Direction

### Art view

- **Screen-space HUD**, not diegetic: the doctors' drones and badges are not used as UI. Layout keeps Voxel Musou's (portrait badge bottom left, HP and Musou gauge along the bottom, minimap top right, dialogue top left).
- **Panels** follow Section 3: navy at 85 %, chamfered corners, silver hairlines. The current doctor's hue appears only on hero elements: the portrait ring, the Musou gauge, the cut-in band.
- **Typography:** two families. Display: a bold calligraphic or brush face for names, 無雙 and seals, kept from the fork because the cut-in moments need it. Text: a clean sans (Noto Sans TC) for everything players must read: education cards, objectives, numbers, menus. Size hierarchy: name 3.8 rem, objective 1.6 rem, body 1.15 rem, minimum readable 13 px.
- **Icons:** flat, single-weight line icons in white or silver; medical pictograms (cross, drop, scan frame, hex) over generic game icons.
- **Animation feel:** precise and quick: panels slide 120–180 ms with ease-out; no bounce. The Musou cut-in alone is cinematic: splash art whips in over a slanted hue band, seal stamps.
- **Gap to close:** the current HUD still carries the fork's wuxia palette (teal HP gradient, gold-brown frames, parchment tones). The teal HP bar collides with the radiation-oncology and nursing hues; the gold frames read as plastic surgery's hue.

### UX view

- **Combat reads first:** HP and the Musou gauge must stay the most prominent HUD items during crowd fights; the education card must never appear during an officer duel or the Musou, only after a KO or between zones, and must be dismissible.
- **Not by colour alone:** the specialty hue identifies the doctor, but every hue-coded element also carries the doctor's name or badge; HP uses its fill length and a heartbeat pulse at low HP, not only red.
- **Text floor:** education cards at ≥16 px body on phones, contrast ≥ 4.5:1 (navy on ivory passes); calligraphy is never used for sentences players must read.
- **Flashing:** the Musou white flash and hit flashes stay under 3 flashes per second, with an option to reduce flashes and screen shake.
- **Input:** every menu works with keyboard alone and gamepad alone; touch targets ≥ 44 px when mobile controls arrive.

### Conflict and decision

The art view keeps brush calligraphy for names and the cut-in; the UX view accepts it there but not for readable text. The real choice is how far to re-theme the fork's HUD frames: **(a)** full re-theme to navy, silver and the hero's hue now; **(b)** only recolour the clashing parts (teal HP bar → white with the hue-free heartbeat, gold frames → silver) and keep the rest.

**Decided (user, 2026-12-10): (a) full re-theme.** Panels, frames, bars and minimap move to navy, silver hairlines and chamfered corners; the current doctor's hue appears only on hero elements; HP is white with a heartbeat pulse and red only at low HP; brush calligraphy stays for names, 無雙 and seals only.

## 8. Asset Standards

### Art view

**Formats and naming**
- **3D heroes:** built in code as voxel models, in `musou/src/chars/<id>/model.js`. The kit file is `kit.js` beside it. There is one mesh per rig joint, plus separate glow meshes on the emissive material.
- **2D art:** `musou/assets/portraits/<id>-badge.png` is a 64×64 pixel-art head (HUD, roster, dialogue). `<id>-cut.png` is the Musou cut-in bust, 1000 px tall from painted art (`--art`) or 900 px from a photo. Both come from `musou/tools/portrait2d.py` with `--accent` set to the specialty hex. If they are missing, the game shows the 20×20 portrait drawn in code.
- **Not in the repo:** PNG, JPG, WEBP, GLB and glTF files are never committed (gitignore). Portraits of real people stay local. Any future GLB follows the same rule and is delivered outside git.

**Voxel scale tiers**

| Tier | Voxel size |
|---|---|
| Hero body | 0.0125 m |
| Hero head | 0.013 m |
| Instruments | 0.01 m |
| Drones | 0.012 m |
| Legacy (Zhao Yun) | 0.025 m body, 0.0175 m head |
| Crowd soldier | 0.042 m |

**LOD approach:** heroes have one LOD only, because the camera always frames them. Crowd soldiers have three:
- **Near:** full detail, within 8 m of the camera.
- **Mid:** the same parts rebuilt at double voxel size, up to 28 m.
- **Far:** plain coloured boxes beyond that.

Officers stay at full detail at any distance. A new silhouette has to read at the far tier.

**Export settings:** flat-shaded, colour stored per vertex, no textures on voxel models. Glow accents go on a separate emissive mesh, never painted into the body colours.

### Technical view

**Geometry**

| Asset | Triangles (main pass) | Source |
|---|---|---|
| Surgeon | 83.8k, 43 meshes, 6 materials (6.1k triangles glow) | Measured, excluding cloth chains |
| Doctor | 64.2k | Measured |
| Zhao Yun | 30.9k | Measured |
| Zhang Fei | 99.4k | Measured |
| Crowd soldier, near | about 4.9k | Code comment |
| Crowd soldier, mid | about 1.2k | Code comment |
| Crowd soldier, far | about 450 | Code comment |

Every hero mesh also draws in the shadow pass. The project sets no vertex budget. Suggested ceiling for a new doctor: at or below the surgeon (84k triangles, 45 meshes). This is a proposal, not a project number.

**Draw calls (limit 400)**
- **Hero:** about one call per mesh (43 for the surgeon), roughly doubled by the shadow pass.
- **Crowd:** one instanced call per body part, per LOD, per army. Empty batches are hidden. Shadows use simple stand-in shapes.
- **Effects:** each particle pool is one instanced call. Pooled meshes cost one call each (rings 8, cracks 6, walls 4).
- **Post:** about 4 full-screen passes plus the bloom levels.
- **Total per frame:** not measured (unverified). Before sign-off, capture `renderer.info.render.calls` during a C6 finisher in a full crowd. Trade-off: merging a hero's joint meshes would cut calls, but every joint has to move on its own, so it isn't possible.

**Memory (limit 600 MB):** no texture memory budget is set. The scene buffer is full-resolution half-float with 4× MSAA plus depth, and drawn at 1× device pixel ratio. Unverified on high-DPI phones.

**Emissive and bloom rules (from `post.js`)**
- Bloom starts at luminance 1.5, with a 0.5 soft knee. Blue-dominant light gets up to 2.5× effective luminance, so cyan and azure glow before gold, orange or magenta at equal brightness.
- Bloom input is capped at 1.6 per channel.
- Before tone mapping, any colour whose brightest channel is above 2.5 is scaled down with its hue kept.
- Light that is bright overall fades to white (hotDesat), so values that are too hot lose their specialty hue.
- **Surgeon reference values:** brightest channel 1.9–2.6, other channels 0.6–1.6. Blade glow (`heat`) is 0.9 → 1.8. `GLOW_MAT` emissive intensity is 1.6.
- **Proposed rule for new specialties:** keep the brightest channel between 1.9 and 2.5. Keep the weaker channels low enough to hold the hue: green 145° needed G:R of about 2.8:1. Warm hues (42° gold, 26° orange) need about +20% to bloom like the cool hues.

**VFX standards**

*How a new specialty recolours the shared kit.* Every colour below is linear RGB (HDR above 1) unless marked hex.
- **`fx.*`** (fills in `ZY_FX`; any key left out stays Zhao Yun ice blue): `needle hot burst flash slash pulse light crack wall ring shard glint glitter`.
- **`fx.trail`**: `{white, fringe, hot, glow, grad}`.
- **`fx.ghost`**: 5 hex colours for the dodge afterimages.
- **`fx.mu`**: `{crack, wall, light}` for the Musou ground layers.
- **`fx.glow`**: hex.
- **`look.pal.*`**: `rays ring bolt burst ko glow mote rib rib2 aura dim cool wash`, plus the `look.cut` CSS and band colour.
- **`sig.*`**: `roar core wave beam charge`.
- **`heat`**: `[hex, base, charge, musou]`.
- **Model**: the `GLOW_MAT` emissive hex and intensity, drone LED and beam colours, and `m.blade.emissive`.
- **Required:** a new kit must set every key listed. The Zhao Yun defaults `look.pal.rib2` [0.95, 0.4, 1.6] and `bolt` are violet and fall in the range reserved for the cancer.

*Section 3 motifs mapped to effect pieces*

| Motif | Existing pieces | Status |
|---|---|---|
| Hairline blade arcs | ribbon trail, slash cut, spark needles | Exists |
| Flowing ribbon curves | trail with `grad`; stitch dashes as short needles; double ring as two ring calls | Exists |
| Pulse waves | ring pool, glitter for mote groups | Exists. Only 8 rings, so heavy ripple use steals rings from other effects |
| Converging beams | streak and beam pool, `sig.beam` | Exists. The crosshair ring is new |
| Scan-line sweep | none | **New piece needed.** The square scan frame and grid flicker are new too |
| Hex lattices | none | **New piece needed.** Hex ring and reticle ticks are new too |

I didn't check whether the ring shader can draw non-circular shapes (unverified).

*Particle caps (fixed pools, the de facto ceilings)*

| Pool | Cap |
|---|---|
| sparks (additive) | 1400 |
| hot (normal blending) | 700 |
| debris (casts shadows) | 2000 |
| dust | 900 |
| trail | 56 samples |
| kit-view waves | 48 |

Only the first 6 enemies hit in a frame get the full burst, and Musou hits get a smaller one. There is no mobile particle or overdraw budget and no mobile quality tier. The only automatic step-down lowers MSAA (4× → 2× → off) when frames run over 20 ms. A new specialty has to fit inside these pools, not add its own.

*Keeping magenta and the specialty hues apart*
- No specialty palette entry may have red and blue both above green. That is the cancer's magenta signature (`#ff4ad0`, nodules `#e060d0`/`#ff6ae0`).
- Additive overlaps add up toward white. If 3 or more layers stack, keep each layer's brightest channel at 2.0 or below.

*Precision, never gore, as technical rules (proposed; none enforced yet)*
- Spark and needle lifetime 0.4 s or less. Flash 0.15 s or less.
- No spark or needle wider than 0.05 m (the current default is 0.045 m).
- No red-dominant (R > 2×G) or dark (luminance under 0.1) particles from a hero hit.
- No fluid sprites or decals.
- KO debris turns into light motes, ending at zero size within 1.5 s.

*Conflicts (ideal / constrained / trade-off)*
- **Normal-hit sparks:** ideal is every hit in the specialty hue. Constrained: `NEEDLE_WARM`, `FLASH_WARM`, `SLASH_WARM`, `PULSE_WARM` and `EMBER` are shared red-orange and gold for every kit. Trade-off: recolouring them changes all existing kits.
- **KO aftermath:** ideal is a hit that dissolves into light. Constrained: KO body blocks bounce, settle and stay, and they cast shadows. Trade-off: removing them loses impact weight but brings the debris pool down.
- **Crowd warnings:** ideal is magenta. Constrained: the crowd flares a red star before a blow and flashes a red kill tint (`KILL` [1, 0.25, 0.12]).
- **Warm hues vs the grade:** ideal is gold (42°) and orange (26°) reading as specialty hues. Constrained: the default grade lifts highlights toward gold, the wide bloom levels lean warm, and the shared contact effects are gold too. Trade-off: brighter warm hues bloom more easily but fade to white sooner. I didn't check whether the hospital map's look overrides this (unverified).

**Notes:** hero triangle counts are measured (kit models built headless); crowd counts come from code comments. There is no `docs/engine-reference/` in this repo, so three.js r186 specifics are taken from the project's own code. The "Conflicts" above are carried into the effects pass (see the status note at the top).

## 9. Reference Direction

Every reference is for style only: we take a technique and never an asset, a character design, a font or a UI layout. No reference's palette comes with it. Violet and magenta stay with the cancer, and each doctor's light is their specialty hue (Section 4).

**1. Voxel Musou (the base, MIT): the voxel look and crowd scale**
- **Take beyond the fork:** the contrast between fine and coarse voxels, used as rank (hero 0.0125 m against crowd 0.042 m). The glow lives on separate emissive meshes, so a doctor still reads as a line of specialty light at the far LOD, and the cancer's magenta seams read as a lit pattern across the crowd.
- **Avoid:** the fork's wuxia palette (ice-blue Zhao Yun defaults, the violet `rib2`/`bolt`, the red kill tint, gold-brown frames). Its look is a starting point to repaint, not a finish.

**2. Dynasty Warriors (KOEI): hero against crowd**
- **Take:** the rhythm of the hit. Hits on officers get a few frames of hit-stop, and the Musou knocks the crowd outward in a radial ring from the hero, so one person visibly clears a circle.
- **Avoid:** blood, fire, explosions, ragdolls that linger, and any KOEI character, font, gauge or cut-in layout. Our crowd breaks up into light motes within 1.5 s (Section 8). The strike is a hairline arc, not a fireball.

**3. Anime character name cards (e.g. Studio Trigger): the focus-moment intro**
- **Take:** the grammar of the intro. A freeze-frame on a low-angle push-in, then the name stamped large across the held frame for about 1 s before play resumes. This suits our brush-calligraphy names and the 仁心 seal.
- **Avoid:** a red and pink palette, fan-service and full-screen text clutter. We show one name in brush script and one specialty line in Noto Sans TC on a slanted band in the hue. Faces stay calm, never manic (Section 5).

**4. *Big Hero 6* (Disney Animation): hopeful medical tech**
- **Take:** the idea that armour is care. White plates are segmented over a soft base with clean panel lines, technology reads as gentle and trustworthy, and labs are bright and evenly lit. Drones should feel like the doctor's companions, not weapons platforms.
- **Avoid:** round, inflatable, mascot proportions (our doctors are tall A-line heroes), the film's city styling, and red armour. Ring lights and laminar light come from the real operating centre (Section 6), not from the film.

**5. Anti-reference: medical horror (*Dead Space*, horror-game hospitals, *Surgeon Simulator*)**
- **Take nothing.** Use these as a rejection checklist: exposed anatomy, fluids, organs, wounds, grime, broken or flickering fixtures, red emergency lighting, the dark corridor where something jumps out.
- **Test:** if a frame, a cancer design or an effect could be mistaken for any of these, it fails Principle 3. The cancer is eerie and masked, never disgusting. The hospital is always clean and bright.

**Notes:** references were drafted from general knowledge and not re-checked against the works. Alternatives considered: *Elysium*'s med-bay (closer ring-scanner look, but gritty with a graphic body-repair scene, which risks Principle 3 for a patient audience); *Persona 5* cut-ins (overlap with #2 and a red-and-black palette).
