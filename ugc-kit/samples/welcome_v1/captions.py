# Build TikTok-style ASS captions from whisper word timestamps (film time = seg time + offset)
import json
OFF2 = 241/24.0
def words(f):
    d=json.load(open(f"qc/{f}.json"))
    return [w for s in d["segments"] for w in s["words"]]
groups = [
    ("seg1_take1", 0.0, [["Hey,","come","here","for","a","sec,"], ["Welcome","to","my","page."],
                        ["It's","all","girls'","clothing,","cute","everyday","pieces","I'd","actually","wear."]]),
    ("seg2_take2", OFF2, [["This","cream","hoodie","is","so","soft,"], ["I","basically","live","in","it."],
                          ["So","follow","along,","okay?"], ["I'll","post","new","drops","soon."]]),
]
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
events=[]
for f,off,gs in groups:
    ws=words(f); i=0
    for g in gs:
        chunk=ws[i:i+len(g)]; i+=len(g)
        got=[w["word"].strip() for w in chunk]
        assert [x.lower() for x in got]==[x.lower() for x in g], (got,g)
        st=chunk[0]["start"]+off; en=chunk[-1]["end"]+off+0.15
        events.append([st,en," ".join(g)])
# avoid overlaps
for k in range(len(events)-1):
    events[k][1]=min(events[k][1], events[k+1][0]-0.02)
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1088
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: TT,Montserrat,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,90,90,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open("welcome_v1_captions.ass","w") as o:
    o.write(hdr)
    for st,en,t in events:
        o.write(f"Dialogue: 0,{ts(st)},{ts(en)},TT,,0,0,0,,{t}\n")
        print(round(st,2), round(en,2), t)
