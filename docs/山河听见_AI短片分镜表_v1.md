# 《山河听见》AI 短片分镜表 V1

依据文档：[山河听见_完整剧本正文_v1.md](/Users/yao/Projects/Codex/AI短片/docs/山河听见_完整剧本正文_v1.md)  
目标时长：约 6 分钟  
分镜数量：36 镜  
整体影像风格：克制悲壮、写实电影感、低饱和色彩、豫剧舞台视觉中心、暴力不直给  

## Skill 适配说明

- 本表按 `screenplay-master` 的 4-6 分钟弧光模式控制：开场与结尾镜像、30 秒内进入记忆催化、危机位于后 1/3、结尾完成情绪回收。
- 本片不是付费竖屏短剧，因此 8 个场景属于创作需要，不套用“≤3 场景”硬限制。
- 豫剧部分按 `yuju-opera-style` 执行：必须能看出河南豫剧声腔、身段、水袖、锣鼓、服化道和舞台调度，不退化成泛泛的 Chinese opera。
- 主版按 16:9 电影短片设计；若转 9:16，人物脸、手、水袖、红枪穗和字幕安全区需二次裁切检查。

## 统一生成约束

- 敌人尽量不露完整正脸，用靴子、枪口、白手套、军刀、背影表现压迫。
- 戏台唱段要稳，台上镜头越来越庄重，台下镜头越来越碎。
- 红枪穗水袖扣是贯穿母题，必须在开场、定情、登台、枪响、幸存、交接六处出现。
- 黑屏段不生成屠杀画面，只做声音和少量前后镜头衔接。
- 杨靖宇段只做精神回响，镜头短、冷、肃穆，不抢主线。
- 画面提示词优先保持人物服装、年龄、道具一致，避免每镜角色漂移。
- 所有戏曲提示词优先写明 Henan Yuju opera / 河南豫剧，不使用泛化的 Chinese opera 作为主风格。

## 角色视觉基准

| 角色 | 视觉关键词 |
|---|---|
| 阿生 | 19 岁河南戏班武生，清瘦沉稳，粗布戏服，持武生长枪，眼神内敛，动作护人多于表达 |
| 玉铃 | 18 岁豫剧花旦兼闺门旦，旧嫁衣与戏服之间切换，灵动但眼神极稳，水袖内侧藏红枪穗 |
| 玉春堂 | 40 出头戏班班主，朴素粗布长衫，腰间旱烟袋枪，表情隐忍，动作守规矩 |
| 赵有财 | 20 岁左右胖翻译官，长衫不合身，赔笑、冒汗、躲眼神，最后一刻有短暂人味 |
| 小满 | 8 岁戏班边孩子，瘦小，旧棉袄，常在戏箱旁偷看；现代为残缺老兵，克制安静 |
| 杨靖宇 | 东北雪原背影，极瘦、肩背直，破旧冬装，不给传奇化正脸 |

## 分镜表

| 镜号 | 时长 | 场次 | 景别 / 运镜 | 画面内容 | 台词 / 唱词 | 声音设计 | AI 视频提示词 |
|---|---:|---|---|---|---|---|---|
| 01 | 7s | 现代戏台黄昏 | 远景，缓慢推近 | 翻修过的确山古戏台立在黄昏里，木梁新旧交错，空椅被风轻轻吹动。 | 无 | 远处孩子练嗓，风声很轻 | 现代河南确山古戏台，黄昏暖光，木梁新旧交错，空观众席，克制写实电影感，低饱和，缓慢推镜 |
| 02 | 9s | 现代戏台黄昏 | 中近景，侧后方静镜 | 老年小满坐在台侧阴影里，只露出残缺轮廓和仅剩的手。 | 旁白：那年，他们叫我们唱欢迎戏。 | 孩子练唱渐弱 | elderly Chinese veteran sitting beside restored Henan Yuju opera stage in shadow, one hand visible, restrained composition, no sensationalized injury, cinematic realism |
| 03 | 8s | 现代戏台黄昏 | 特写，微距 | 老年小满手指摩挲红枪穗水袖扣，旧红穗没有散。 | 旁白：可我们确山人的腔，唱不了投降。 | 豫剧锣鼓点从远处浮起 | close up old hand touching faded red spear tassel sleeve clasp, Henan Yuju opera prop, shallow depth of field, symbolic red accent |
| 04 | 6s | 转场 | 极近特写，红色满屏 | 红枪穗随风晃动，红色占满画面，转入过去。 | 无 | 现代练嗓转为旧年锣鼓 | red tassel fills frame, soft motion blur, match cut transition into wartime memory |
| 05 | 9s | 戏班后台夜 | 全景，轻微横移 | 油灯下的戏班后台，旧戏箱、铜镜、红纸、半旧嫁衣，空间穷但有喜气。 | 无 | 油灯、针线、轻锣 | wartime Henan Yuju opera troupe backstage, oil lamp, old costume boxes, copper mirror, red wedding paper, warm dim light, intimate cinematic scene |
| 06 | 10s | 戏班后台夜 | 中景，镜中构图 | 玉铃试嫁衣，阿生站门口攥着礼物。玉铃从铜镜里看他。 | 玉铃：阿生哥，你明儿娶媳妇，也摆这张冷脸？ | 夜虫、轻笑 | young Henan opera actress in worn red wedding dress before copper mirror, shy young martial actor at doorway, warm oil lamp, tender restrained mood |
| 07 | 8s | 戏班后台夜 | 手部特写，轻推 | 阿生递出红枪穗水袖扣，针脚歪，线头露。玉铃接过。 | 阿生：我重新缝。 | 布料摩擦、细小呼吸 | close up young man's hand giving handmade red tassel sleeve clasp to young opera actress, crooked stitches, oil lamp glow, emotional detail |
| 08 | 10s | 戏班后台夜 | 中近景，静镜 | 玉铃笑他笨，又把水袖扣藏到袖口内侧。阿生看见后忍住笑。 | 玉铃：想得美。送出去的东西，还能往回要？ | 低声笑，后台轻锣 | young Henan Yuju opera actress secretly fastening red tassel inside water sleeve, young man shy smile, tender pre wedding moment, period Henan Yuju opera backstage |
| 09 | 8s | 戏班后台夜 | 中景，门框构图 | 玉春堂拿旱烟袋枪敲门框，提醒二人明日拜堂前不许哭花脸。 | 玉春堂：明儿拜堂前，谁也不许哭花脸。 | 烟袋敲木门框 | middle aged Henan Yuju opera troupe master with tobacco pipe gun tapping wooden doorframe, warm dim backstage, fatherly restraint |
| 10 | 7s | 院门深夜 | 近景，突然静到震动 | 红喜字贴在门上，被枪托砸门震动。 | 无 | 砰，砰，砰 | close up red wedding character paper on wooden gate shaking from rifle butt impact, wartime night, tense low light |
| 11 | 7s | 院门深夜 | 中景，手部压迫 | 玉春堂握紧旱烟袋枪，站在门内迟疑。 | 村长画外：玉兄弟，开开吧。 | 枪托砸门后短静 | Henan Yuju opera troupe master gripping tobacco pipe gun inside courtyard gate, red wedding paper, tense wartime night, cinematic shadows |
| 12 | 8s | 院门深夜 | 低角度局部 | 门开，村长被伪军押着，日本兵只露靴、枪口、白手套、军刀。 | 无 | 靴声、枪栓 | low angle partial view of soldiers boots rifle muzzles white gloves sword, Chinese village gate at night, faceless oppressors, tense realism |
| 13 | 10s | 院门深夜 | 中近景，轻微推近 | 赵有财挤进来赔笑，看到玉铃和阿生时笑僵。 | 赵有财：少佐明儿到镇上，要听戏。 | 他压低的翻译声 | young overweight Chinese collaborator interpreter in ill fitting gown, sweating forced smile, sees old acquaintances, courtyard night tension |
| 14 | 7s | 院门深夜 | 特写，静镜 | 枪口顶住红喜字，红纸被蹭破。 | 玉春堂：明儿是小女大喜。 | 纸被刮破声，油灯火苗 | rifle muzzle pressing into red wedding paper on wooden door, torn paper, symbolic destruction, cold green night tone |
| 15 | 10s | 院门深夜 | 双人中景，压迫构图 | 玉铃直视赵有财，阿生半步挡在她身前。赵有财躲眼。 | 玉铃：赵有财，你还认得这台上的腔吗？ | 院子死静 | young opera actress confronts sweating collaborator, young martial actor half shields her, wartime Chinese courtyard, restrained anger |
| 16 | 6s | 院门深夜 | 中近景，收束 | 玉春堂闭眼，吐出“唱”。赵有财松口气却不敢看人。 | 玉春堂：唱。 | 靴声离开，门关 | troupe master closes eyes and yields under threat, torn red wedding paper, soldiers leaving, tragic restraint |
| 17 | 9s | 破戏台白日 | 远景，缓慢横移 | 破戏台挂着歪斜“欢迎”布条，台下村民被枪逼站成一片。 | 无 | 风、压抑人群呼吸 | old rural opera stage under occupation, crooked welcome banner, villagers forced to stand by rifles, daytime dusty light, grim realism |
| 18 | 9s | 破戏台白日 | 中近景，背影 | 日本少佐坐台下正中，只拍半背影、白手套、军刀。旁边乡亲被枪托击倒。 | 无 | 咳嗽、枪托闷响 | Japanese officer faceless half back view with white gloves and sword, rural opera audience under threat, restrained non graphic violence |
| 19 | 10s | 破戏台白日 | 舞台全景，稳定镜头 | 阿生持枪登台，玉铃水袖一展，袖口红枪穗闪过。 | 无 | 锣鼓起，初始偏喜庆 | Henan opera stage, young martial actor with spear, young actress unfurls water sleeves, hidden red tassel flash, formal stage composition |
| 20 | 12s | 破戏台白日 | 中近景，缓慢推近 | 玉铃看见枪、村长、小满，眼神由灵动变稳，开口唱。 | 唱：爹娘给我河南腔，不是让我唱投降。 | 豫剧唱腔成为主声 | young Henan opera actress on stage, determined eyes, villagers and rifle muzzles below, cinematic close medium shot, dignified resistance |
| 21 | 10s | 破戏台白日 | 中景，跟随身段 | 阿生一怔后站稳，枪尖压低半寸，护在玉铃身侧。 | 唱：今日台前一声吼，山河听见也回响。 | 锣鼓由喜转烈 | martial opera actor shifts from performance to protection, spear angled low, actress singing beside him, stage becomes battlefield |
| 22 | 10s | 破戏台白日 | 台下中近景，碎切感 | 少佐偏头问赵有财，赵有财冒汗撒谎。 | 少佐：她在唱什么？赵有财：祝将军威风。 | 掌心汗、低声翻译 | sweating collaborator beside faceless officer, white glove in foreground, rural opera stage in background, tense deception |
| 23 | 16s | 破戏台白日 | 舞台中全景，稳定 | 玉铃继续唱给乡亲听，阿生步步挡枪口，村民眼里含泪。 | 唱：老槐树下埋忠骨，麦田风里起刀枪。 | 锣鼓更烈，台下压抑 | opera actress sings defiantly to villagers, martial actor shielding her with spear movements, old stage, red black gold palette |
| 24 | 14s | 破戏台白日 | 小满视角，低位窥看 | 小满躲在戏箱缝边看台上，红穗、水袖、枪口在他视野里交错。 | 唱：若问女儿怕不怕，怕的是低头见爹娘。 | 儿童呼吸、唱腔 | child hiding beside opera prop box, watching stage through narrow gap, water sleeves and rifle muzzles, fearful wide eyes |
| 25 | 6s | 破戏台连续 | 中近景，静止后突变 | 少佐慢慢举手，士兵喊停，锣鼓短停半拍。玉铃没有停。 | 无 | 锣鼓突然空半拍 | white gloved hand rising to stop performance, opera stage tension, stillness before violence, faceless officer |
| 26 | 9s | 破戏台连续 | 舞台低角度，推近 | 玉铃往前一步，水袖扬起如旗。 | 唱：戏台三尺非虚场，枪口底下也有光。 | 豫剧唱腔孤立突出 | low angle young opera actress stepping forward, water sleeves like flag, defiant dignified, old stage under occupation |
| 27 | 7s | 破戏台连续 | 快切三连 | 少佐朝天开枪，鸟群惊飞，孩子哭声被捂住。 | 无 | 枪响、鸟群、孩子闷哭 | pistol fired into sky by faceless officer, birds burst from trees, villagers flinch, non graphic tense wartime scene |
| 28 | 8s | 破戏台连续 | 特写三连 | 阿生瞳孔、玉铃袖口红枪穗、小满眼睛。 | 唱：一腔不跪山河在，今日红妆作戎装。 | 心跳渐起 | rapid closeups young man's shocked eyes, red tassel in water sleeve, child watching from prop box, intense cinematic montage |
| 29 | 9s | 破戏台连续 | 主观晃动，半黑半亮 | 枪响后唱腔断。阿生跌向玉铃，世界耳鸣，画面边缘发黑。 | 无 | 枪响后真空、耳鸣 | subjective disoriented shot, young martial actor rushing to fallen opera actress on stage, blurred edges, no graphic gore, tragic |
| 30 | 14s | 破戏台连续 | 中近景，静镜 | 阿生抱住玉铃，摸到水袖扣，说出婚约。红穗从袖口滑出一点。 | 阿生：铃儿，明儿还拜堂。 | 耳鸣中有微弱掌声 | young man holding dying opera actress on old stage, red tassel slipping from sleeve, restrained grief, no melodrama |
| 31 | 7s | 破戏台连续 | 中景到黑屏 | 阿生轻放玉铃，拾枪摆冲阵身段，冲向台下，画面切黑。 | 无 | 一声枪接入黑屏 | martial opera actor with spear charges from stage, performance becomes real resistance, abrupt cut to black |
| 32 | 18s | 黑屏段 | 黑屏 | 无画面。只用声音完成灾难。 | 赵有财极轻：小满，别出声。 | 枪声、木板、布裂、求救、锣鼓滚落、旱烟袋枪落地像梆子、再一声枪、全静 | black screen audio only, non graphic wartime massacre implied through layered sound, restrained ethical depiction |
| 33 | 8s | 黑屏后 | 低位特写，暗处 | 小满的小手从戏箱缝伸出，摸到红枪穗水袖扣，攥进掌心。 | 残声：山河听见也回响。 | 远远残存唱腔 | small child's hand emerging from dark opera prop box, picking up red tassel sleeve clasp from dusty floor, aftermath silence |
| 34 | 18s | 东北雪原 | 远景到中远景，风雪遮挡 | 杨靖宇背影站在冷白雪原，手里嚼树根，哨兵来报敌人合围。 | 战士：司令，敌人又合围上来了。 | 风声吞掉一切 | Northeast China snowy forest, gaunt resistance commander shown only from behind, eating tree root, harsh cold white palette, solemn realism |
| 35 | 12s | 东北雪原 | 背影定镜，雪掠镜头 | 杨靖宇站直，说“考验我们的时候到了”。战友身影被风雪吞没，只剩背影。 | 杨靖宇：兄弟们，考验我们的时候到了。 | 风声中远远叠入河南戏腔 | back view of commander standing straight in blizzard, soldiers fading into snow, tattered coat like flag, solemn historical echo |
| 36 | 24s | 现代戏台日 | 中景到空镜组接 | 现代孩子练唱。老年小满把红枪穗交给小女孩，小女孩问，老人答“一口腔”。孩子们唱四句，镜头只拍戏台、天空、空椅、水袖。 | 小女孩：爷爷，这是啥？老年小满：一口腔。孩子唱完整四句。 | 清亮童声，无配乐或极轻弦乐 | modern Henan opera stage in daylight, elderly veteran gives faded red tassel to young opera girl, children sing, clean heritage atmosphere, restrained hopeful ending |

## 时长核算

| 段落 | 镜号 | 预计时长 |
|---|---|---:|
| 现代开场 | 01-04 | 30s |
| 婚前后台 | 05-09 | 45s |
| 伪军夜访 | 10-16 | 55s |
| 破戏台唱段 | 17-24 | 90s |
| 枪响与诀别 | 25-31 | 60s |
| 黑屏灾难与幸存 | 32-33 | 26s |
| 东北雪原回响 | 34-35 | 30s |
| 现代传承结尾 | 36 | 24s |
| 合计 | 01-36 | 360s |

当前版本按 6 分钟执行版控制。若后续生成效果需要更多呼吸感，优先扩展 20、23、30、36 四个镜头。

## 关键镜头优先级

| 优先级 | 镜号 | 说明 |
|---|---|---|
| 必拍 | 03 | 红枪穗现代开场，建立母题 |
| 必拍 | 07-08 | 定情信物，建立爱情线 |
| 必拍 | 14 | 枪口蹭破喜字，压迫具象化 |
| 必拍 | 19-23 | 豫剧唱段，短片核心 |
| 必拍 | 28-30 | 枪响、红穗、诀别 |
| 必拍 | 32 | 黑屏声音段，避免暴力直给 |
| 必拍 | 33 | 小满幸存并拾起红穗 |
| 必拍 | 36 | 红穗交接与“一口腔” |
| 可压缩 | 11-13 | 夜访铺垫可合并 |
| 可压缩 | 34-35 | 杨靖宇段已经控制在 30s，可继续压到 20-25s |

## 后续拆分建议

下一步建议拆成三个制作文档：

1. `角色设定图提示词_v1`：固定五个主角与杨靖宇背影的视觉一致性。
2. `场景设定图提示词_v1`：现代戏台、后台、院门、破戏台、雪原五大场景。
3. `音效与剪辑节奏表_v1`：尤其细化唱段、枪响后耳鸣、黑屏段和现代童声。
