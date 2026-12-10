# Game Brief: 乳醫無雙 (Breast Center Musou)

## In your words

> 我們是癌症醫院 主要是 收集醫師卡片對抗癌症

> 就是直接用癌症 然後我們先以乳癌為主 各種不同期別與加成 然後醫師們就是要整合 對戰過程中中融入衛教資訊。稀有度以教職等級區分

> 我做這個最主要是想要介紹醫師 跟 乳醫院中心的服務以及環境 角色卡片出場動畫要有如電影角色聚焦時刻 可以參考日本動漫角色出場那種動畫。 然後透過團隊整合 去對抗乳癌。乳癌怪物不要只用細胞應該也要把它稍微擬人化

> 角色人物介紹要比照 3DRPG 可以旋轉放大縮小的 展示與動畫。

> 那我們先以醫院 醫師 以及業務介紹來當作開發方向

> https://github.com/mike007jd/voxel-musou 我發現這個遊戲機制完全就是我想要的風格 只是美術設計我需要換掉

> （SURGEON 設定圖）這張多角度圖片可以拿來建模嗎？ 把人物角色做出來

> 那就是 先把部分導入 然後 主要是視覺部分 還有特效

**Pitch:** 乳房醫學中心的醫師們穿上科幻醫療裝甲，在真實場景改編的醫院裡一騎當千，擊退擬人化的乳癌軍團。

**Genre:** 3D musou action (one hero against crowds), built on the Voxel Musou fork (`musou/`).

**Controls:** WASD move, J attack string, K charge, I Musou, Space jump, L / Shift dodge; touch and gamepad later.

**Question:** 玩家（病友、家屬、新進醫療人員）打完一場後，記得住這位醫師是誰、擅長什麼、乳醫中心長什麼樣子嗎？

**Hooks:** 真實醫師化身裝甲英雄，配上動漫式的出場與無雙特寫；敵人是擬人化的癌症（沉默者、擴散者、偽裝者、潛行者）。

**Intent:** promotes the hospital, its doctors and services (you said); resident training is a separate later project (you said).

## Look and references
- Look: 3D voxel battle models (fine voxels for heroes, coarse for crowds) under the game's own post pipeline; heroes in navy medical coats with white and silver armour plates and neon accent light per specialty; painted / photo-based 2D portraits and full-body splash art for close-ups; the cancer army in purple-magenta with pale faceless masks and glowing seams. *(inferred (strong) from the SURGEON sheet and the built game)*
- References: Voxel Musou (mechanics and voxel style, MIT), Dynasty Warriors (hero-versus-crowd feel, cut-ins), Japanese anime character introductions (focus moments). Style inspiration only, original art (you said).
- View: 3D · Camera: third-person chase camera, character viewer with orbit and zoom.

## First minute
The doctor appears in a focus-moment intro, the HUD names them and their specialty, and the hospital plaza fills with the cancer army. A few attack strings clear a path; the Musou gauge fills; the Musou cut-in shows the doctor's splash art, and the screen-wide strike lands on the crowd.

## Challenge
Officers of the cancer army (each a cancer behaviour) arrive within the first two minutes and take a full string to break; later stages and subtypes add buffs. *(guessed)*

## Core loop
- Clear crowds → fill the Musou gauge → Musou on the officers → next zone of the hospital.
- Each officer KO shows a short patient-education line. *(provisional)*

## Goal & fail state
- Win: defeat the zone's cancer officers and reach the last area of the hospital map. Fail: the doctor's health reaches zero.

## Features
- [x] Voxel doctor officers with full movesets (示範醫師, 外科醫師)
- [x] Hospital map (plaza, lobby, surgery centre, pathology and wards)
- [x] Cancer army (anthropomorphised, four officers)
- [x] Hi-res pixel badges and Musou cut-in splash art
- [ ] Art bible for every future doctor and the effects
- [ ] Effects pass: per-specialty light, hit and Musou effects
- [ ] Patient-education lines on officer KO

## Your systems
- Doctor roster with rarity by academic rank · later
- Card collection and gacha · later
- Patient education in battle · thin stand-in

## Keep
- The Voxel Musou mechanics and feel *(you said)*

## Avoid
- Copying Blizzard or KOEI assets (style inspiration only) *(you said)*
- Real portraits in the public repo (generated portraits stay gitignored) *(provisional)*

## Out of scope
- PvP *(you said)*
- Resident learning passport (separate project) *(you said)*

## Build order
1. Visual identity and effects language (art bible), then the effects pass on the two doctors and the cancer army.
2. More doctors from character sheets made with the same prompt.
3. Education lines and the story chapter.

---
**Who it's for / what they feel:** patients, families and new staff; they meet the Breast Center's doctors as heroes and feel the team is on their side.

**Games you love / don't:** love Voxel Musou (the mechanics, you said), Hearthstone (card collection, earlier idea), Dynasty Warriors (hero cut-ins).
