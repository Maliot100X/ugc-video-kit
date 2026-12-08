# TikTok-style captions from Whisper word timestamps (spoken-captions skill: verbatim words, word times untouched,
# 2-4 words per card, spoken word lit). Film time = segment time + offset. Placed over the torso/hips, never the face.
import json
OFF2 = 13.625  # seg1 trimmed at the first fully covered (black) frame
HL = r"{\c&H00D7FF&}"  # warm yellow highlight (BGR)
def words(f):
    d=json.load(open(f"qc/{f}.json")); return [w for s in d["segments"] for w in s["words"]]
groups = [("seg1_take2",0.0,[["Okay,","hoodie","girl"],["to","date","night,","watch."],["This","black","satin"],["slip","dress,"],["look","how","it","moves."],
                           ["It's","so","soft"],["and","the","straps","adjust"],["and","these","gloves"],["go","past","the","elbow."],["Give","me","one","sec."]]),
          ("seg2_take1",OFF2,[["Okay.","Same","girl."],["See","how","the","satin"],["just","falls?"],["And","the","back."],["Look."],
                           ["Hoodie's","my","lazy","day."],["This","is","my"],["going","out","me."],["Want","the","link?"],["Comment","satin."]])]
def ts(t):
    t=max(t,0); h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
cards=[]
for f,off,gs in groups:
    ws=words(f); i=0
    for g in gs:
        ch=ws[i:i+len(g)]; i+=len(g)
        got=[w["word"].strip().lower() for w in ch]
        assert got==[x.lower() for x in g],(got,g)
        cards.append([(w["word"].strip(),w["start"]+off,w["end"]+off) for w in ch])
    assert i==len(ws),(f,i,len(ws))
events=[]
for k,c in enumerate(cards):
    st=c[0][1]; en=max(c[-1][2]+0.25, st+0.6)
    if k+1<len(cards): en=min(en,cards[k+1][0][1]-0.02)
    for j,(w,ws_,we) in enumerate(c):
        a=ws_ if j>0 else st
        b=c[j+1][1] if j+1<len(c) else en
        txt=" ".join((HL+x+r"{\c&HFFFFFF&}") if jj==j else x for jj,(x,_,_) in enumerate(c))
        events.append((a,b,txt))
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1088
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: TT,Montserrat,80,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,2,2,90,90,700,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open("outfit_change_v1_captions.ass","w") as o:
    o.write(hdr)
    for a,b,t in events: o.write(f"Dialogue: 0,{ts(a)},{ts(b)},TT,,0,0,0,,{t}\n")
for c in cards: print(round(c[0][1],2), round(c[-1][2],2), " ".join(x for x,_,_ in c))
