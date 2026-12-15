# -*- coding: utf-8 -*-
"""《锣影》43 镜分镜画面数据（本地 Tela 生成用）"""
STYLE = ("Art style: classic Chinese animation line drawing (lao guoman gou-xian), mineral pigment flat colouring, "
         "silk-scroll paper texture, ink outlines, muted dark palette, film grain, 1980s Shanghai Animation Film Studio "
         "aesthetic, old Liaozhai ghost-story illustration, 16:9 storyboard film still.")
TAIL = " No text, no watermark, no captions, no border."

ZP = "Zhou Po, a 60-year-old Chinese woman with a gaunt angular face, sharp slanted brows, narrow eyes, deep lines, dark crimson padded jacket, gold hairpins in a grey bun, frayed cuffs"
SQ = "Shen Qing, a 30-year-old lean Chinese man with a square jaw, tired eyes with faint dark circles, indigo-blue cotton robe with tea stains at cuffs, neat topknot with loose strands"
SS = "the storyteller, a 50-year-old thin Chinese man in a grey cloth gown holding a small wooden block and a folded fan, faint smile lines, cool eyes"
XL = "the county magistrate, a 45-year-old round-faced man with small eyes and a mild Buddha-like smile, dark official robe and official hat, benign and mediocre, not sinister"

SHOTS = [
    ("01-01", "Wide shot from behind rows of teahouse patrons toward a wooden storytelling table in an old Chinese teahouse; " + SS + " sits behind the table about to strike a small wooden block; " + SQ + " stands by the side counter; warm daylight pours through the door; full hall of seated guests, lively quiet atmosphere.", ["teahouse", "storyteller", "shenqing", "gavel"]),
    ("01-02", "Wide empty shot of the same old Chinese teahouse front hall at night, rows of empty wooden tea tables, dark cold window lattice, dim interior lit only by faint cold night light, no people, still and deserted.", ["teahouse"]),
    ("01-03", "Medium-wide shot on the flagstone street outside the teahouse at night, " + ZP + ", standing in front of the wooden shopfront facing the empty street, setting an old small cloth shoe on the ground beside her feet and raising a brass gong to strike, cold night street, dim warm lantern light, no other people.", ["zhoupo", "teahouse", "gong", "shoe"]),
    ("01-04", "Medium close shot from inside the teahouse looking out through a wooden window lattice, " + SQ + " standing close behind the window looking out at Zhou Po outside with her shoe and gong, dark interior, cold street outside, window frame framing the view.", ["shenqing", "teahouse", "zhoupo"]),
    ("01-05", "Extreme wide night shot of an old flagstone street; Zhou Po is a small figure in front of the teahouse with a gong; the dark street stretches away toward a river landing in the distance; cold blue night, dim lantern, lonely atmosphere.", ["zhoupo", "teahouse"]),

    ("02-01", "Medium shot inside the teahouse, the storyteller behind his desk mid-tale raising his small wooden block about to strike, tea guests leaning in, warm daylight at the doorway, Shen Qing by the counter in background.", ["storyteller", "teahouse", "shenqing"]),
    ("02-02", "Wide shot from the counter side of the teahouse hall, patrons covering their ears and hurrying toward the door, half-finished tea cups on tables, sunflower-seed shells on the floor, Shen Qing standing at the counter looking down at the tables, bright daylight at the doorway.", ["teahouse", "shenqing"]),
    ("02-03", "Two-shot medium on the flagstone street at the teahouse doorstep, " + SQ + " cupping his hands politely and speaking to " + ZP + ", who stands by the door with a gong and a cloth shoe beside her, pale daytime light.", ["shenqing", "zhoupo", "teahouse", "gong", "shoe"]),
    ("02-04", "Two-shot medium close from Shen Qing's shoulder, " + ZP + " raising the old small cloth shoe in her hand toward him, Shen Qing looking at the shoe, daytime.", ["zhoupo", "shenqing", "shoe", "teahouse"]),
    ("02-05", "Low-angle close-up by the stone doorstep, Zhou Po bending to place the small cloth shoe on the ground, the brass gong edge entering frame, daylight.", ["zhoupo", "shoe", "gong", "teahouse"]),

    ("03-01", "Wide shot of the empty teahouse at night, Shen Qing by the counter with a ledger, a few guests, cold night outside the window, leftover warm lamp on the tables.", ["teahouse", "shenqing"]),
    ("03-02", "Same wide shot of the teahouse hall in daytime, fewer guests, Shen Qing by the counter writing in the ledger, bright windows, sparse tables.", ["teahouse", "shenqing"]),
    ("03-03", "Medium close high-angle from the counter side, Shen Qing looking down at the ledger, nearly empty tables, daylight on the counter.", ["shenqing", "teahouse"]),
    ("03-04", "Two-shot medium beside the storyteller's table, the storyteller folding his paper fan and speaking to Shen Qing, Shen Qing standing by the counter, pale cold daylight, the hall losing its warmth.", ["storyteller", "shenqing", "teahouse"]),
    ("03-05", "Night interior, empty teahouse hall, Shen Qing sitting alone at a table facing the window, cold night light, empty chairs around, sleepless and still.", ["shenqing", "teahouse"]),
    ("03-06", "Two-shot medium close in front of the teahouse counter, Zhou Po leaning close to Shen Qing with the gong lifted near his ear, the old cloth shoe placed on the floor by the counter, Shen Qing seated at the counter, daytime window light on the counter edge.", ["zhoupo", "shenqing", "teahouse", "gong", "shoe"]),
    ("03-07", "Medium close beside the counter, Shen Qing standing up facing Zhou Po, his hand clenched then loosening, tension, daylight from the window.", ["shenqing", "zhoupo", "teahouse"]),

    ("04-01", "Two-shot wide inside the teahouse in front of the counter, Zhou Po sitting on the floor slapping her leg and wailing, the old cloth shoe pulled back by her feet, the brass gong rolled on the floor, Shen Qing bending toward her, dim daylight.", ["zhoupo", "shenqing", "teahouse", "gong", "shoe"]),
    ("04-02", "Two-shot wide at the same counter corner, Shen Qing reaching to pull Zhou Po's arm, his palm slipping and pushing her shoulder, she stumbles back two steps toward the wooden counter corner, dramatic moment, daylight.", ["zhoupo", "shenqing", "teahouse"]),
    ("04-03", "Medium close on Shen Qing frozen in place after pushing, staring at his own hand, then looking down toward Zhou Po on the floor by the counter corner, daylight.", ["shenqing", "teahouse"]),
    ("04-04", "Medium close looking down at Zhou Po lying on the floor by the counter corner, still gripping the old cloth shoe in her hand, backlit low angle, dim.", ["zhoupo", "shoe", "teahouse"]),
    ("04-05", "Extreme close-up low side angle: a thin line of blood trickling from Zhou Po's temple onto the old cloth shoe on the stone floor by the counter foot, muted colour, not gory.", ["shoe", "zhoupo", "teahouse"]),

    ("05-01", "Three-shot medium in a small teahouse back room, Zhou Po lying on a wooden bed unconscious, an elderly physician sitting by the bed taking her pulse, Shen Qing standing at the foot of the bed, dim room lit by window.", ["zhoupo", "shenqing", "backroom"]),
    ("05-02", "Close-up of hands at a wooden table, Shen Qing counting a string of copper coins, the bed with Zhou Po in the background, daylight across the table edge.", ["shenqing", "backroom"]),
    ("05-03", "Medium wide of the back room at night, oil lamp on the table, Zhou Po lying unconscious on the bed, Shen Qing keeping watch by the lamp, dark warm glow.", ["zhoupo", "shenqing", "backroom"]),
    ("05-04", "Medium close on Shen Qing lifting the worn cloth shoe near the lamp, turning it over to show the worn-through hole in the sole, Zhou Po lying on the bed behind, warm lamp light.", ["shenqing", "shoe", "backroom", "zhoupo"]),
    ("05-05", "Close-up of hands: Shen Qing placing the cloth shoe back into Zhou Po's open palm, her fingers slowly closing around it, warm lamp glow, bed edge.", ["zhoupo", "shoe", "backroom"]),

    ("06-01", "Wide shot of a Chinese county court hall, " + XL + " seated behind the raised desk, " + ZP + " standing below with her head wrapped in cloth holding the shoe, " + SQ + " kneeling, the storyteller standing to the side, soft daylight from high windows.", ["xianling", "zhoupo", "shenqing", "storyteller", "court"]),
    ("06-02", "Medium shot in the court hall, Shen Qing kneeling and arguing, the storyteller standing to the side testifying, Zhou Po standing still, the magistrate's desk ahead, soft daylight.", ["shenqing", "storyteller", "zhoupo", "xianling", "court"]),
    ("06-03", "Medium close on the round-faced magistrate behind his desk, mild smile, speaking calmly, soft daylight, not menacing.", ["xianling", "court"]),
    ("06-04", "Medium shot in the court hall, Zhou Po holding up the cloth shoe toward the magistrate, the storyteller leaning close to kneeling Shen Qing whispering, soft daylight.", ["zhoupo", "storyteller", "shenqing", "xianling", "court"]),
    ("06-05", "Medium shot of the magistrate behind the desk pronouncing judgment, Shen Qing kneeling below, Zhou Po standing, soft even daylight, solemn but not gloomy.", ["xianling", "shenqing", "zhoupo", "court"]),
    ("06-06", "Two-shot close on Shen Qing kneeling and looking up into Zhou Po's empty eyes, she stands holding the shoe looking back, soft daylight, no extra lighting effects.", ["shenqing", "zhoupo", "court"]),

    ("07-01", "Medium shot at the teahouse doorstep, Shen Qing handing a string of copper coins to Zhou Po's hand, she stands outside, door pillar, daylight, quiet.", ["shenqing", "zhoupo", "teahouse"]),
    ("07-02", "Medium shot inside the teahouse front hall, the storyteller behind his table striking the wooden block, Shen Qing standing by the window holding a tea cup listening, warm interior turning dusk.", ["storyteller", "shenqing", "teahouse", "gavel"]),
    ("07-03", "Medium close from the storyteller's side toward Shen Qing by the window, the tea cup in his hand trembling, warm cup, cool window light.", ["shenqing", "teahouse"]),
    ("07-04", "Wide night shot at the river landing, Zhou Po on the bank facing the dark water, the old cloth shoe at her feet, raising the gong, cold dusk, water glinting darkly.", ["zhoupo", "riverbank", "gong", "shoe"]),
    ("07-05", "Medium close from behind Shen Qing's shoulder inside the window, looking out toward the direction of the river landing, warm dim interior, cold window outside.", ["shenqing", "teahouse"]),

    ("08-01", "Close-up of hands at a market stall counter, Zhou Po's hands exchanging a small stack of silver for a stack of joss paper, the old cloth shoe with her, plain local lighting, no shop sign or text.", ["zhoupo", "paper", "shoe"]),
    ("08-02", "Medium shot at the river landing at night, Zhou Po sitting by a small fire on the bank feeding joss paper into the flames, river water behind, warm firelight on her face, first relaxed expression.", ["zhoupo", "riverbank", "paper"]),
    ("08-03", "Medium close at the riverbank fire, Zhou Po sitting facing the river speaking softly, firelight on her face, cold dark water behind.", ["zhoupo", "riverbank"]),
    ("08-04", "Two-shot medium wide at the teahouse doorway in early morning, Zhou Po standing in front with the gong and the shoe at her feet, Shen Qing placing a small wooden stool beside her feet, cold pale morning light, teahouse lantern.", ["zhoupo", "shenqing", "teahouse", "gong", "shoe"]),
    ("08-05", "Wide establishing shot of the flagstone street in early morning, Zhou Po a small figure striking a gong in front of the empty teahouse, a small wooden stool beside her, one hanging lantern, empty street, cold pale dawn, camera pulling far away.", ["zhoupo", "teahouse", "gong"]),
]

def full_prompt(p):
    return p + " " + STYLE + TAIL
