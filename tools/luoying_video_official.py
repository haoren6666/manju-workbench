# -*- coding: utf-8 -*-
"""《锣影》视频生成官方 H3 提示词（I2VA schema + || 分窗 + <d> 台词）
依据 tela h3-prompt-writing（base-en.txt）与 h3 分窗规则；第1集先行。"""

ALIGN = "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."

def i2va(desc, sound, align=True):
    body = f"integrated_multimodal_description: {desc}\n\noverall_soundscape: {sound}\n\nnon_diegetic_music: N/A"
    return (ALIGN + "\n\n" + body) if align else body

# 01-01 24s -> 4 窗 (wf175 wo39)
EP1 = {
 '01-01': " || ".join([
   i2va("2D-animated classic Chinese ink-line illustration style with silk-scroll paper texture and soft film grain. [Shot 1] From behind rows of seated tea guests in an old teahouse hall, looking toward the storyteller at the wooden table near the warm sunlit doorway. The camera pushes in with small amplitude at slow speed toward the storyteller. The thin storyteller in a grey cloth gown sits behind the table with a small wooden block and a folded fan; tea guests settle in their seats, steam rises from porcelain cups, dust motes drift in the warm daylight.", "Low murmur of tea guests, porcelain cups clinking softly, gentle rustle of robes, warm teahouse room tone.", True),
   i2va("[Shot 1] The camera keeps pushing in with small amplitude at slow speed toward the storyteller's table; the backs of the seated guests fill the foreground. The storyteller lifts the small wooden block and brings it down once on the tabletop with a crisp dry knock. The chatter drops away into stillness as the guests hush and turn their heads toward him.", "One clear dry wooden knock on the table; the murmur fades into a quiet hall; a wooden chair creaks once.", False),
   i2va("[Shot 1] In the hushed hall the thin grey-gowned storyteller, with a steady, slightly hoarse storytelling voice (S1), moves his folded fan slightly and says: <d>[Chinese] 话说古时有一妇人，夜夜寻子，寻到后来，连自己叫的是谁都不记得了。——欲知后事，且听下回分解。</d> The seated guests stay motionless and listen; the camera continues its slow push-in; warm light falls across the table.", "Quiet hall tone, faint creak of benches, dry rustle of cloth as the storyteller gestures, slow breathing of the listening guests.", False),
   i2va("[Shot 1] The storyteller closes his fan and lifts the small wooden block slightly, cool eyes on the guests, holding a teasing pause at the end of his tale. The seated guests remain still and wait; steam curls from the teacups. The camera settles into a steady medium shot of the storyteller at the table with the empty hall in warm daylight.", "The hall stays silent; a small dry click as the wooden block is lifted; a soft collective breath from the waiting guests.", False),
 ]),

 '01-02': i2va(
   "2D-animated classic Chinese ink-line illustration style with silk-scroll paper texture and soft film grain. [Shot 1] A static wide shot inside the old teahouse hall at night after closing: rows of empty wooden tea tables, the wooden window lattice dark and cold, a dim hanging lantern swaying slightly near the doorway, cold blue night light on the floor. No people in the hall. The camera holds a static shot as the lantern flame trembles in the draft.", "Low night street ambience outside, faint wind at the window lattice, a distant gong strikes three times far down the street, a pause, then two more soft strikes; dim empty room tone.", True),

 '01-03': " || ".join([
   i2va("2D-animated classic Chinese ink-line illustration style with silk-scroll paper texture and soft film grain. [Shot 1] Medium shot on the cold night street before the old teahouse, dim warm lantern above the door, blue night air. Zhou Po, a gaunt sixty-year-old woman in a dark crimson padded jacket with grey bun and gold hairpins, stands facing the empty street holding a brass gong and a wooden mallet, an old small cloth shoe resting by her feet. The camera pushes in with small amplitude at slow speed; thin mist drifts across the flagstones; her breath fogs faintly.", "Cold night street ambience, soft wind, faint distant water sound, quiet rustle of her padded jacket.", True),
   i2va("[Shot 1] Zhou Po bends down carefully and sets the old cloth shoe on the flagstone at her feet; the worn fabric touches the stone with a soft scuff. She straightens, lifts the brass gong in one hand and the wooden mallet in the other, and strikes the gong once. The clear metallic ring spreads into the quiet night street as the camera keeps pushing in slowly.", "Soft scuff of cloth shoe on stone; one clear bright gong strike with a long metallic ring fading into night air.", False),
   i2va("[Shot 1] Zhou Po raises the gong and strikes it in two slow deliberate beats, pauses, then one softer beat; the gong rings through the empty street toward the river landing. No figure appears in the dark; the lantern light trembles on the wet flagstones. The camera holds close as her hairpins catch the dim warm light and her shoulders ease forward.", "Two measured gong strikes, a pause, one softer gong strike, each with a warm metallic tail fading into night street ambience.", False),
   i2va("[Shot 1] Zhou Po lowers the mallet, stands still facing the empty street, and calls out in a soft, cracked, almost whispering voice: <d>[Chinese] 阿囡——</d> The night wind stirs her sleeves; the gong hangs at her side; the street stays dark and empty. The camera holds still on her lined face and the old shoe at her feet.", "A soft cracked calling voice; then only night wind, faint street tone and a last dim gong hum.", False),
 ]),

 '01-04': i2va(
   "2D-animated classic Chinese ink-line illustration style with silk-scroll paper texture and soft film grain. [Shot 1] Medium close from behind Shen Qing's shoulder toward the wooden window lattice. Exactly two people appear in the entire shot: Shen Qing, a lean thirty-year-old man in an indigo-blue robe with his hair in a topknot, stands inside the dark teahouse looking out through the lattice; outside on the cold street stands Zhou Po alone, a gaunt sixty-year-old woman in a dark crimson padded jacket with grey bun and gold hairpins, holding a brass gong and a wooden mallet, an old cloth shoe resting by her feet. The wooden window grid divides the dim warm interior from the cold blue street. The camera holds a static shot with a very slight slow push-in. Shen Qing's low tired voice (S1) murmurs: <d>[Chinese] 又是她。</d> Outside Zhou Po lifts the brass gong again; Shen Qing stays still behind the lattice, watching. No neighbour appears, no second old woman, no other person ever enters the frame.",
   "Muffled gong strike outside through the window pane, night wind in the street, faint cold draft at the window frame, low teahouse room tone.", True),

 '01-05': i2va(
   "2D-animated classic Chinese ink-line illustration style with silk-scroll paper texture and soft film grain. [Shot 1] Extreme wide night shot along an old flagstone street; Zhou Po is a small figure in her dark crimson jacket before the teahouse, the lantern glowing dim and warm by the door. The dark street recedes into cold blue darkness toward a river landing in the distance, faint mist hanging low. The camera pulls out with small amplitude at slow speed, the shopfront and the small figure shrinking into the street; the lantern sways gently; no other figure appears anywhere.",
   "Night street wind and low ambience; distant gong sounds drift away down the street, a faint echo returns from the river direction; soft footsteps of wind-blown dust.", True),
}

OFFICIAL = dict(EP1)
