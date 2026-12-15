# -*- coding: utf-8 -*-
"""《锣影》全片配音（声墨）：28句逐句情绪表 + 创建/绑定/设情绪"""
import json, os, sys
sys.path.insert(0, r'C:\漫剧工作台\tools')
from shengmo_client import call

PROJECT_FILE = r'C:\漫剧工作台\luoying_voice_project.json'
MODEL = 'ming-3.0-tts-0.5b'

# (镜号, 角色, 台词, 情绪, 强度, 语速可选)
LINES = [
    ('01-01', '说书先生', '话说古时有一妇人，夜夜寻子，寻到后来，连自己叫的是谁都不记得了。——欲知后事，且听下回分解。', '沉稳的说书腔，尾音放缓，留一个悬念', 0.45, 1.0),
    ('01-03', '周婆', '阿囡——', '带着哭腔的轻声呼唤，颤抖、怕惊着谁', 0.75, 0.9),
    ('01-04', '沈清', '又是她。', '压低声音，疲惫又无奈', 0.5, None),
    ('01-04', '邻里', '这婆子夜夜敲，敲得孩子都不敢睡。', '不耐烦地抱怨', 0.45, None),
    ('02-01', '说书先生', '那孩子沉入河底', '沉痛压制，语调压低', 0.5, None),
    ('02-03', '沈清', '婆婆，白日里铺子要做生意，您晚上敲，行吗？', '客气温和，克制地商量', 0.45, None),
    ('02-04', '周婆', '你见过吗？就这个鞋。', '小心试探，带着一点盼头', 0.55, None),
    ('02-04', '沈清', '……没见过。', '迟疑、心虚，声音发轻', 0.45, None),
    ('02-04', '周婆', '那我敲错了？', '失神地低问，愣愣的', 0.6, None),
    ('03-04', '说书先生', '我这醒木，压不住她那面锣。沈掌柜，对不住，我改日再来。', '愧疚、无奈，放软了语气', 0.5, None),
    ('03-05', '沈清', '就一句……一句轻一点，不行吗？', '疲惫委屈，压在嗓子里的自问', 0.7, 0.95),
    ('04-01', '周婆', '我喊我的孩子，碍着你了？！你也要把我孩子藏起来？！', 'angry', 0.9, None),
    ('04-02', '沈清', '婆婆您先起来——', '慌乱着急，语速快', 0.75, 1.05),
    ('04-03', '沈清', '……婆婆？', '惊慌发颤，气声', 0.6, None),
    ('05-01', '郎中', '脑震荡，伤在里头。人醒了也未必记得事。', '冷静平稳地陈述', 0.35, None),
    ('05-01', '郎中', '伤得重。她要有个好歹，你这是要吃官司的。', '严肃告诫，语气沉', 0.5, None),
    ('05-02', '沈清', '我不知道……我只是推了一下。', '茫然、害怕、自责', 0.7, None),
    ('05-03', '周婆', '阿囡……别怕……', '昏迷梦呓，虚弱又温柔', 0.65, 0.9),
    ('05-04', '周婆', '阿囡……娘来迟了……', '昏迷中哽咽，微弱', 0.7, 0.9),
    ('06-02', '沈清', '大人，是她先——', '急切抢话，声音抬高', 0.8, None),
    ('06-03', '县令', '我知道。可律法只看伤情，不看谁先吵的。她伤了是真的，你推人是真的。', '和气温和，语重心长', 0.45, None),
    ('06-04', '说书先生', '这堂上讲的不是理，是账。', '压低声音，冷峻清醒', 0.4, None),
    ('06-05', '县令', '沈清推人致伤，判赔银五两，分期偿还。退堂。', '平稳地宣判，官方口吻', 0.5, None),
    ('07-02', '说书先生', '……那孩子是在河埠丢的，那年发大水，尸骨无存。他娘从此夜夜提锣，喊的不是魂，是那句没来得及说的“别怕”。', '沉缓悲悯，说书人的叹息', 0.6, None),
    ('07-03', '沈清', '阿囡……', '怔怔地低声重复，失神', 0.5, None),
    ('07-03', '说书先生', '她敲的是魂，丢的是自己。', '平静而苍凉', 0.5, None),
    ('08-03', '周婆', '阿囡，娘今天有钱了，给你多烧点。', '释然、柔和，带一点笑', 0.45, None),
    ('08-04', '说书先生', '钱能赔伤，赔不回人。', '低声，苍凉', 0.55, None),
]

VOICES = {
    '周婆': 'v-b547c06966',
    '沈清': 'v-d2de8dd76c',
    '说书先生': 'v-eec8bc3b17',
    '县令': 'v-e37da2bc19',
    '郎中': 'sm-young-m',
    '邻里': 'sm-young-f',
}

def get_or_create():
    if os.path.exists(PROJECT_FILE):
        return json.load(open(PROJECT_FILE, encoding='utf-8'))['id']
    text = '\n'.join(f'{role}：{t}' for _, role, t, _, _, _ in LINES)
    r = call('create_project', {'name': '锣影_全片配音（逐句情绪）', 'text': text})
    pid = r['id']
    json.dump({'id': pid}, open(PROJECT_FILE, 'w', encoding='utf-8'), ensure_ascii=False)
    return pid

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'setup'
    pid = get_or_create()
    print('PID', pid)
    if cmd == 'setup':
        print('set_project', call('set_project', {'project_id': pid, 'model': MODEL}))
        p = call('get_project', {'project_id': pid})
        roles = [r['name'] for r in p['roles']]
        print('roles', roles)
        for rn, vid in VOICES.items():
            if rn in roles:
                print('set_role', rn, call('set_role', {'project_id': pid, 'role': rn, 'voice': vid}))
        # verify sentence count
        p = call('get_project', {'project_id': pid})
        print('sentences', len(p['sentences']), 'total', p.get('total'))
        for i, s in enumerate(p['sentences'][:3], 1):
            print(i, s['role'], s['text'][:30])
    elif cmd == 'emotion':
        p = call('get_project', {'project_id': pid})
        print('sentences', len(p['sentences']))
        for i, (shot, role, t, emo, strength, speed) in enumerate(LINES, 1):
            args = {'project_id': pid, 'index': i, 'emotion': emo, 'emotion_strength': strength}
            if speed:
                args['speed'] = speed
            r = call('set_sentence', args)
            ok = isinstance(r, dict) and (r.get('ok') is True or 'error' not in r)
            print(i, shot, role, 'ok' if ok else r, flush=True)
