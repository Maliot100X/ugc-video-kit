import json,re
d=json.load(open('chains_raw.json'))
en={}
for p in ['en_part1.tsv','en_part2.tsv','en_part3.tsv','en_part4.tsv']:
    for l in open(p,encoding='utf-8'):
        if l.strip():
            k,v=l.rstrip('\n').split('\t',1); en[k]=v
films=[]
for l in open('films_en.tsv',encoding='utf-8'):
    if l.strip():
        k,v=l.rstrip('\n').split('\t',1); films.append((int(k[1:]),v))
films.sort()
def film_for(n):
    cur=''
    for s,v in films:
        if s<=n: cur=v
    return cur
def beats(r):
    if r['fmt']=='list':
        t=r.get('_time','')
        m=re.match(r'^([\d.]+)[–-]([\d.]+)s$',t)
        if m:
            dur=float(m.group(2))-float(m.group(1))
            return f"{t} (≈{dur:.2f}s)"
        return t
    p=r['_paren']
    parts=re.split(r'[|｜]',p,1)
    dur=parts[0].strip(); typ=parts[1].strip() if len(parts)>1 else ''
    return dur, typ
# body part / type
rules=[
 ('face / expression', r'blink|wink|smile|smirk|gaze|eyes|laugh|giggle|grin|cry|tears|deadpan|expression|pout|kiss'),
 ('hair', r'hair|ahoge|ponytail'),
 ('head', r'head|chin|look-back|look back|turn to front|nod'),
 ('hands / gesture', r'hand|finger|palm|paw|fist|heart|wave|point|gesture|clap|snap|salute|chin-support|arms?\b'),
 ('clothing / fabric', r'skirt|dress|fabric|cloth|tulle|sleeve|veil|shawl|collar|jacket|shirt|zipper|tassel|sock|stocking|outfit|fur'),
 ('prop', r'prop|mic\b|cup|bouquet|flower|daisy|cookie|rose|bottle|gourd|violin|fan|board|bag|suitcase|cigarette|ball|sword|blade|scythe|phone|earphone|hat|glasses|shoe|heel'),
 ('legs / feet', r'leg|kick|knee|foot|feet|toe|ankle|step|walk|gait|stride|hop|jump|squat'),
 ('hips / torso', r'hip|pelvis|torso|body roll|waist|sway'),
 ('spin / turn', r'spin|turn|rotation|pirouette'),
 ('floor / kneeling', r'kneel|floor|prone|lie|lying|ground'),
 ('camera / transition', r'camera|transition|cut|pov|framing|composition|loop|whip'),
]
def btype(name_en, name_cn):
    s=(name_en+' '+name_cn).lower()
    tags=[]
    for lab,pat in rules:
        if re.search(pat,s): tags.append(lab)
    return ', '.join(tags[:3]) if tags else 'full body'
rows=[]
for r in d:
    n=int(r['id'][1:])
    name_en=en[r['id']]
    typ=''
    if r['fmt']=='list':
        durb=beats(r)
    else:
        durb,typ=beats(r)
    bt=btype(name_en,r['_name'])
    if typ:
        typ_en=en.get('_','')
        bt = bt + (f" · tag: {typ}" if typ else '')
    src = f"{r['file'].replace('reports/','reports/')}:{r['line']}"
    if r['id'] in ('K323','K324'):
        src += ' (also reports/D001_鸣潮变装.md)'
    rows.append((r['id'], r['_name'], name_en, bt, durb, src, film_for(n)))
json.dump(rows,open('index_rows.json','w'),ensure_ascii=False,indent=0)
print(len(rows))
for x in rows[:3]+rows[354:357]+rows[-2:]: print(x)
