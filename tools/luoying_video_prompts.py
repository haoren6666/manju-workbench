# -*- coding: utf-8 -*-
"""《锣影》43镜 视频生成 prompt（基于已批准分镜画面 + 分镜稿运镜/动作/情绪）"""
from luoying_shots import SHOTS, STYLE

# 逐镜时长（秒），按分镜稿时间码
SECONDS = {
    '01-01': 24, '01-02': 18, '01-03': 24, '01-04': 20, '01-05': 14,
    '02-01': 22, '02-02': 21, '02-03': 25, '02-04': 28, '02-05': 14,
    '03-01': 10, '03-02': 10, '03-03': 12, '03-04': 24, '03-05': 21, '03-06': 19, '03-07': 14,
    '04-01': 19, '04-02': 24, '04-03': 20, '04-04': 17, '04-05': 20,
    '05-01': 27, '05-02': 21, '05-03': 28, '05-04': 21, '05-05': 18,
    '06-01': 19, '06-02': 21, '06-03': 23, '06-04': 21, '06-05': 21, '06-06': 15,
    '07-01': 26, '07-02': 25, '07-03': 19, '07-04': 17, '07-05': 18,
    '08-01': 21, '08-02': 24, '08-03': 22, '08-04': 28, '08-05': 20,
}

MOTION = {
    '01-01': "The camera pushes slowly in from the back of the hall toward the storyteller's table; the storyteller lifts the small wooden block and taps it once on the table, tea guests quiet down and turn to listen; warm dust drifts in the daylight.",
    '01-02': "Fixed wide shot; the empty hall stays still, night wind nudges the hanging lantern slightly, cold light flickers on the window lattice; no people move.",
    '01-03': "Camera pushes in slowly; Zhou Po bends to set the old cloth shoe by her feet, raises the brass gong and strikes it softly, then leans toward the empty street and calls gently; her sleeves move in the night breeze.",
    '01-04': "Very slow push from behind Shen Qing's shoulder toward the window lattice; he stays still and watches; outside, Zhou Po lifts the gong again; faint wind moves the cloth.",
    '01-05': "Camera pulls back slowly along the night street; Zhou Po's small figure recedes before the teahouse, the street deepens toward the river landing; the lantern sways gently, cold mist drifts.",
    '02-01': "Slow push-in; the storyteller raises the wooden block and brings it down, freezes as the gong sounds from the doorway; the guests stir and look toward the door.",
    '02-02': "The camera pans gently toward the doorway as patrons hurry out covering their ears; Shen Qing remains by the counter, eyes lowered; cups still on the tables, seed shells on the floor.",
    '02-03': "Steady two-shot; Shen Qing cups his hands politely and speaks softly; Zhou Po slowly raises her head, her eyes drift for a moment.",
    '02-04': "Slow push-in; Zhou Po lifts the old cloth shoe between them; Shen Qing looks down at the shoe, then answers quietly; Zhou Po does not step closer.",
    '02-05': "Low-angle fixed close shot; Zhou Po bends and sets the cloth shoe down on the stone slab; the gong edge enters the frame; the shoe lands with a soft tap.",
    '03-01': "Fixed wide shot; Shen Qing slowly writes in the ledger by the counter; the lamp flame flickers gently; cold night outside; his shoulder shifts slightly with his breath.",
    '03-02': "Same fixed wide shot in daylight; Shen Qing keeps writing in the ledger; fewer cups on the tables; dust drifts in the pale daylight.",
    '03-03': "Slow push-in; Shen Qing turns a page and writes in the ledger; the empty tables stay quiet; daylight falls on the counter.",
    '03-04': "Gentle tracking as the storyteller closes his folding fan and steps toward the door; Shen Qing stays by the counter, watching him go.",
    '03-05': "Slow push-in on Shen Qing sitting alone at the table in the dark hall, facing the window where the gong sounds; he breathes quietly, fingers restless.",
    '03-06': "Fixed shot; Zhou Po leans close to Shen Qing, lifting the gong near his ear; the cloth shoe rests on the floor by the counter; Shen Qing stays seated, tense.",
    '03-07': "Low-angle shot; Shen Qing rises from the counter, his hand clenching then slowly loosening; Zhou Po stays opposite him; daylight from the window.",
    '04-01': "Fixed wide shot; Zhou Po sits on the floor slapping her leg and wailing; the gong rolls to rest; Shen Qing bends toward her; the shoe lies by her feet.",
    '04-02': "Fixed side shot; Shen Qing grabs Zhou Po's arm, she twists away, his palm slips to her shoulder and pushes; she stumbles back two steps toward the wooden counter corner; the gong rolls.",
    '04-03': "Slow push-in; Shen Qing freezes, staring at his own hand, then slowly lowers it; his shoulders stay stiff; Zhou Po lies still in the background by the counter corner.",
    '04-04': "Fixed medium close, looking down; Zhou Po lies motionless by the counter corner, still clutching the cloth shoe; only her shallow breathing moves.",
    '04-05': "Fixed extreme close-up; a thin line of blood slowly trickles down from her temple and drops onto the old cloth shoe on the floor; the drop lands with a tiny dark stain.",
    '05-01': "Slow push-in; the physician takes Zhou Po's wrist, lifts her eyelid and frowns, then turns to speak to Shen Qing; Zhou Po lies still; Shen Qing stands at the foot of the bed.",
    '05-02': "Close-up; Shen Qing's hands count copper coins one by one onto the wooden table; his fingers pause slightly.",
    '05-03': "Fixed medium wide shot in the back room at night; the oil lamp flickers; Shen Qing keeps watch by the bed; Zhou Po lies unconscious, lips moving faintly in her sleep.",
    '05-04': "Slow push-in over Shen Qing's shoulder as he lifts the cloth shoe near the lamp, turning it over to look at the worn-through hole; the lamp glow trembles.",
    '05-05': "Close-up; Shen Qing places the cloth shoe back into Zhou Po's open palm; her fingers slowly close around it; the lamp glow warm.",
    '06-01': "Fixed wide shot; the magistrate sits behind the desk and nods slightly to open the court; Zhou Po stands holding the shoe, Shen Qing kneels; the storyteller stands at the side; soft daylight.",
    '06-02': "Gentle pan from kneeling Shen Qing to the storyteller at the side and back; Shen Qing argues with raised hands; the storyteller testifies; Zhou Po stands still; the magistrate listens.",
    '06-03': "Slow push-in on the round-faced magistrate; he nods mildly and speaks calmly, not menacing; soft daylight.",
    '06-04': "Gentle pan from Zhou Po raising the cloth shoe to Shen Qing kneeling and the storyteller leaning close whispering; soft daylight.",
    '06-05': "Fixed medium shot; the magistrate pronounces the judgment calmly behind his desk; Shen Qing kneels, Zhou Po stands; soft daylight.",
    '06-06': "Fixed two-shot close-up; Shen Qing kneels and lifts his eyes to Zhou Po; she looks back at him, empty-eyed, holding the shoe; neither speaks.",
    '07-01': "Slow push; Shen Qing hands a string of copper coins into Zhou Po's hand at the doorway; she does not count them; daylight.",
    '07-02': "Slow push-in; the storyteller behind his table taps the wooden block and speaks; Shen Qing stands by the window listening with a tea cup, the lamp warming.",
    '07-03': "Slow tilt up from the tea cup to Shen Qing's face; the tea in his hand trembles gently; warm cup, cool window light.",
    '07-04': "Fixed wide night shot; Zhou Po stands on the bank facing the dark water, lifts the gong and strikes three times, pauses, then strikes again; the old shoe rests by her feet; water glints.",
    '07-05': "Fixed medium close from behind Shen Qing's shoulder; he stands still looking out the window toward the river landing; the curtain moves slightly in the draft; cold window, warm dim room.",
    '08-01': "Close-up; hands exchange a small stack of silver for a stack of joss paper on the stall counter; the paper rustles; the old shoe sits by her side.",
    '08-02': "Slow push-in; Zhou Po sits by the small fire feeding sheets of joss paper into the flames one by one; sparks rise; firelight warms her face as her brow finally softens.",
    '08-03': "Fixed medium close; Zhou Po sits by the fire facing the river, speaking softly, a faint brief smile at the end; the flames flicker on her face, dark water behind.",
    '08-04': "Gentle slight follow; Shen Qing comes out of the door, sets a small wooden stool down beside Zhou Po's feet, and returns inside without a word; she keeps facing the empty street; the gong rests beside her.",
    '08-05': "Very slow pull back along the flagstone street; Zhou Po sits before the closed teahouse striking the gong, the small stool and lantern beside her; the empty street lengthens; morning light cold; her figure recedes into stillness.",
}

_DESC = {sid: (prompt, refs) for sid, prompt, refs in SHOTS}

def video_prompt(sid):
    desc, _ = _DESC[sid]
    return desc + " Motion and camera: " + MOTION[sid] + " " + STYLE + " Subtle living motion only, stable identity, no scene cut, no extra people, no text, no watermark, no captions, no border."

ALL_IDS = [s[0] for s in SHOTS]
