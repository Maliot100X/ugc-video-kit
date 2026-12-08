import sys,re
LIB='/workspace/h3-prompt-journal/case-studies/2026-10-dance-motion-chain-library/'
files={'M':LIB+'dance-motion-chain-h3.md','B':LIB+'reports/BATCH5_单文件版_D002-D015.md'}
data={k:open(v,encoding='utf-8').read().split('\n') for k,v in files.items()}
want=sys.argv[1:]
for w in want:
    for fk,s in data.items():
        for i,l in enumerate(s):
            m=re.match(r'^\s*(?:#{2,6}\s*\**|[-*]\s*\*\*)K(\d+)\b',l)
            if m and 'K'+m.group(1)==w:
                print(f"=== {fk}:{i+1} {l[:260]}")
                if l.lstrip().startswith('#'):
                    for q in range(i+1,i+8):
                        if re.match(r'^\s*(#{2,6}|\*\*片)',s[q]): break
                        if s[q].strip(): print('   ',s[q][:600])
                break
