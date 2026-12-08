import re,json
LIB='/workspace/h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/'
main=open(LIB+'dance-motion-chain-h3.md',encoding='utf-8').read().split('\n')
b5=open(LIB+'reports/BATCH5_单文件版_D002-D015.md',encoding='utf-8').read().split('\n')
out={}
# main file K1-K324
heads=[(i,m) for i,l in enumerate(main) if (m:=re.match(r'^### K(\d+)\s+(.*)$',l))]
for j,(i,m) in enumerate(heads):
    k=int(m.group(1)); title=m.group(2).strip()
    end=heads[j+1][0] if j+1<len(heads) else len(main)
    # stop at next chapter heading
    for q in range(i+1,end):
        if re.match(r'^## ',main[q]): end=q;break
    body=main[i+1:end]
    entry='';h3='';
    for l in body:
        if re.match(r'^- 入态',l): entry=l[2:].strip()
        if re.match(r'^- H3:',l): h3=l[5:].strip()
    # film label: search backwards
    film=''
    for q in range(i,-1,-1):
        mm=re.match(r'^\*\*片\s*<([^>]*)>(.*)$',main[q])
        if mm: film=(mm.group(1)+' '+mm.group(2)).strip('* '); break
        if re.match(r'^## ',main[q]): break
    out[k]=dict(id=f'K{k}',title_cn=title,entry_cn=entry,h3=h3,file='dance-motion-chain-h3.md',line=i+1,film_cn=film,fmt='header')
# batch5
cur=None; lines=[]
for i,l in enumerate(b5):
    m=re.match(r'^# (D\d{3}) ',l)
    if m: cur=(m.group(1),l[2:].strip())
    lines.append(cur)
pats=[r'^\s*#{2,6}\s*\**K(\d+)\b\s*(.*)$', r'^\s*[-*]\s*\*\*K(\d+)\*\*\s*(.*)$', r'^\s*\|\s*\**K(\d+)\**\s*\|(.*)$']
for i,l in enumerate(b5):
    for pi,p in enumerate(pats):
        m=re.match(p,l)
        if m:
            k=int(m.group(1)); rest=m.group(2)
            if k in out: break
            h3='';entry=''
            if pi==0:
                for q in range(i+1,min(i+15,len(b5))):
                    if re.match(r'^\s*#{2,6} ',b5[q]): break
                    if re.match(r'^入态',b5[q].strip()): entry=b5[q].strip()
                    if re.match(r'^H3:',b5[q].strip()): h3=b5[q].strip()[3:].strip()
                title=rest
            else:
                title=rest
            d=lines[i]
            out[k]=dict(id=f'K{k}',title_cn=title.strip(),entry_cn=entry,h3=h3,file='reports/BATCH5_单文件版_D002-D015.md',line=i+1,film_cn=d[1] if d else '',fmt=['header','list','table'][pi])
            break
ks=sorted(out)
print(len(ks), 'missing',[n for n in range(1,519) if n not in out])
json.dump([out[k] for k in ks],open('/workspace/ugc-kit/tools/chains_raw.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(out[k]['fmt'] for k in ks))
print(Counter(bool(out[k]['h3']) for k in ks))
print(Counter((out[k]['file'][:14],out[k]['fmt']) for k in ks))
