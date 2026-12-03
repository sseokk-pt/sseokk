import json, os, sys
P = sys.argv[1]
W, H = 1080, 1920
# (id, start, dur, image, focal "x% y%", kicker, lines[(text, cls)], text block position)
S = [
 ("hook",  0.0, 2.6, "s8.jpg",           "50% 30%", "", [("물리치료사가","md"),("PT를 하면","md"),("뭐가 다를까?","xl")], "low"),
 ("eye",   2.6, 2.5, "cert-license.jpg", "50% 30%", "THE EYE", [("물리치료사 면허","lg"),("통증의 원인부터 찾습니다","md")], 1000),
 ("body",  5.1, 2.6, "c4.jpg",           "50% 35%", "THE BODY", [("NPCA","md"),("클래식 피지크","lg"),("1st","huge")], "low"),
 ("proof", 7.7, 2.6, "b2.jpg",           "50% 35%", "MEMBER", [("−15kg","huge"),("회원님의 실제 변화","md")], "low"),
 ("motto",10.3, 2.4, "f3.jpg",           "50% 50%", "HOW I TRAIN", [("무게보다","lg"),("움직임을","xl"),("먼저 봅니다","lg")], "mid"),
 ("cta",  12.7, 2.8, "s7.jpg",           "50% 30%", "전주 · 포커스 피트니스", [("체형 분석부터","lg"),("시작하는 1:1 PT","lg"),("정현석 트레이너","md")], "low"),
]
TOTAL = 15.5
FONT = """
@font-face{font-family:'Pretendard';src:url('assets/fonts/Pretendard-Medium.woff2') format('woff2');font-weight:500}
@font-face{font-family:'Pretendard';src:url('assets/fonts/Pretendard-Bold.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Pretendard';src:url('assets/fonts/Pretendard-Black.woff2') format('woff2');font-weight:900}
"""
def scene(i, sid, start, dur, img, focal, kicker, lines, pos):
    top = pos if isinstance(pos,int) else {"low": 640, "mid": 560}[pos]
    a=(top-140)/H*100; b=(top+430)/H*100; c=(top+600)/H*100
    ls = "\n".join(f'      <div class="ln {c}"><span id="{sid}-l{j}" data-var-text="{sid}_l{j}">{t}</span></div>' for j,(t,c) in enumerate(lines))
    kick = f'      <div class="kick"><span id="{sid}-kick" data-var-text="{sid}_kick">{kicker}</span></div>' if kicker else ""
    vars_ = [{"id":f"{sid}_l{j}","type":"string","label":f"{sid} line {j+1}","default":t} for j,(t,_) in enumerate(lines)]
    if kicker: vars_.append({"id":f"{sid}_kick","type":"string","label":f"{sid} label","default":kicker})
    huge_idx = [j for j,(_,c) in enumerate(lines) if c in ("huge","xl")]
    return f"""<html data-composition-variables='{json.dumps(vars_, ensure_ascii=False)}'>
<template>
  <style>
    {FONT}
    #root {{ position:absolute; inset:0; overflow:hidden; background:#0B0B0C; font-family:'Pretendard',sans-serif; }}
    #root .ph {{ position:absolute; inset:0; }}
    #root .ph.card {{ inset:auto; left:270px; top:230px; width:540px; height:776px; box-shadow:0 30px 80px rgba(0,0,0,0.6); border-radius:6px; overflow:hidden; }}
    #root .ph img {{ width:100%; height:100%; object-fit:cover; object-position:{focal}; }}
    #root .scrim {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(11,11,12,0.12) 0%, rgba(11,11,12,0.05) {a-8:.1f}%, rgba(11,11,12,0.62) {a:.1f}%, rgba(11,11,12,0.66) {b:.1f}%, rgba(11,11,12,0.15) {c:.1f}%, rgba(11,11,12,0.35) 100%); }}
    #root .txt {{ position:absolute; left:140px; top:{top}px; width:640px; color:#EDEDEA; }}
    #root .kick {{ overflow:hidden; margin-bottom:22px; }}
    #root .kick span {{ display:inline-block; font-size:30px; font-weight:700; letter-spacing:0.22em; color:#D6D7DA; border-top:3px solid #EDEDEA; padding-top:14px; }}
    #root .ln {{ overflow:hidden; line-height:1.12; padding-bottom:6px; }}
    #root .ln span {{ display:inline-block; text-shadow:0 2px 18px rgba(0,0,0,0.55); }}
    #root .md {{ font-size:58px; font-weight:700; }}
    #root .lg {{ font-size:78px; font-weight:900; letter-spacing:-0.02em; }}
    #root .xl {{ font-size:104px; font-weight:900; letter-spacing:-0.03em; }}
    #root .huge {{ font-size:176px; font-weight:900; letter-spacing:-0.04em; line-height:1.0; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div class="ph{' card' if img.startswith('cert') else ''}"><img id="{sid}-img" src="assets/img/{img}" alt="" /></div>
    {'' if img.startswith('cert') else '<div class="scrim"></div>'}
    <div class="txt" data-layout-allow-overflow>
{kick}
{ls}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-img", {{ scale: 1.14 }}, {{ scale: 1.0, duration: {dur}, ease: "power2.out" }}, 0);
    {"tl.fromTo('#"+sid+"-kick', { yPercent: 110 }, { yPercent: 0, duration: 0.35, ease: 'power3.out' }, 0.08);" if kicker else ""}
    const lines = {json.dumps([f"#{sid}-l{j}" for j in range(len(lines))])};
    const big = {json.dumps([f"#{sid}-l{j}" for j in huge_idx])};
    const t0 = 0;
    const still = {"true" if sid=="hook" else "false"};
    lines.forEach((s, k) => {{
      if (still) {{
        tl.fromTo(s, {{ scale: 1.06, transformOrigin: "0% 50%" }}, {{ scale: 1, duration: 0.6, ease: "power2.out" }}, 0);
      }} else if (big.includes(s)) {{
        tl.fromTo(s, {{ yPercent: 105, scale: 0.9 }}, {{ yPercent: 0, scale: 1, duration: 0.42, ease: "back.out(1.6)" }}, Math.max(0, t0 + 0.18 + k * 0.16));
      }} else {{
        tl.fromTo(s, {{ yPercent: 105 }}, {{ yPercent: 0, duration: 0.38, ease: "power3.out" }}, Math.max(0, t0 + 0.15 + k * 0.13));
      }}
    }});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
</html>
"""
for i,s in enumerate(S):
    open(os.path.join(P,"compositions",s[0]+".html"),"w").write(scene(i,*s))
hosts = "\n".join(f'''      <div id="{s[0]}" data-composition-id="{s[0]}" data-composition-src="compositions/{s[0]}.html" data-start="{s[1]}" data-duration="{s[2]}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>''' for s in S)
# sfx: (id, file, start, volume)
SFX = json.load(open(os.path.join(P,"sfx.json"))) if os.path.exists(os.path.join(P,"sfx.json")) else []
aud = "\n".join(f'      <audio id="{a["id"]}" class="clip" src="assets/sfx/{a["file"]}" data-start="{a["start"]}" data-duration="{a["dur"]}" data-track-index="{a.get('track',2)}" data-volume="{a["vol"]}"></audio>' for a in SFX)
open(os.path.join(P,"index.html"),"w").write(f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#0B0B0C; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{hosts}
{aud}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
# SRT for CapCut
def ts(t):
    ms=int(round(t*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
srt=[]
for k,s in enumerate(S):
    srt.append(f"{k+1}\n{ts(s[1]+0.15)} --> {ts(s[1]+s[2]-0.05)}\n"+" ".join(t for t,_ in s[6])+"\n")
open(os.path.join(P,"subtitles.srt"),"w").write("\n".join(srt))
print("ok", [s[0] for s in S])
