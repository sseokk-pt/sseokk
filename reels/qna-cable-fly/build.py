"""Q&A tip reel (FOCUS FITNESS style): title on top, landscape clip in the middle,
big captions under it, wordmark logo below. Edit EDL / TITLE / WORDS, then run:
    python3 build.py .
"""
import json, os, sys

P = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 1080, 1920
SRC = "assets/video/source.mp4"

# ---- edit decision list: (source_in, source_out) played back to back ----
EDL = [(3.0, 7.0), (26.0, 74.0)]


# ---- options: every part has A/B/C; picks.json chooses one per part ----
OPTIONS = {
  "title": {"label": "제목 문구", "A": ["어깨 말고 <hl>가슴</hl>에 꽂히는", "케이블 플라이 꿀팁"],
            "B": ["케이블 플라이 할 때", "<hl>어깨</hl>가 아프다면?"],
            "C": ["<hl>가슴</hl> 자극 2배 올리는", "케이블 플라이 자세"]},
  "hook":  {"label": "첫 3초 문구", "A": "케이블 플라이,\n<hl>어깨</hl>가 먼저 아프다면?",
            "B": "이거 하나만 맞추면\n<hl>가슴</hl>에 꽂힙니다", "C": ""},
  "caption": {"label": "자막 스타일", "A": "outline", "B": "box", "C": "karaoke"},
  "layout": {"label": "화면 배치", "A": "band", "B": "full", "C": "big", "D": "fullband"},
  "logo":  {"label": "로고", "A": "wordmark", "B": "emblem", "C": "both"},
}
OPTION_DESC = {
  "caption": {"A": "흰 글씨 + 검은 테두리, 핵심 단어 노란색", "B": "흰 박스 위 검은 글씨", "C": "말하는 단어가 노랗게 따라감"},
  "layout": {"A": "참고 영상처럼 가로 영상 가운데", "B": "세로 화면 꽉 채움, 제목이 영상 위", "D": "위 검은 띠에 제목 + 아래 세로 영상", "C": "가로 영상 크게, 자막은 영상 위"},
  "logo": {"A": "FOCUS FITNESS JEONJU 글자", "B": "타원 엠블럼", "C": "글자 + 영상 위 작은 엠블럼"},
  "hook": {"C": "첫 문구 없이 시연만"},
}
PICKS = {k: "A" for k in OPTIONS}
if os.path.exists(os.path.join(P, "picks.json")):
    PICKS.update(json.load(open(os.path.join(P, "picks.json"))))
TITLE = OPTIONS["title"][PICKS["title"]]
HOOK = {"start": 0.0, "end": 3.9, "text": OPTIONS["hook"][PICKS["hook"]]}
CAPSTYLE = OPTIONS["caption"][PICKS["caption"]]
LAYOUT = OPTIONS["layout"][PICKS["layout"]]
LOGO = OPTIONS["logo"][PICKS["logo"]]
KEYWORDS = ["가슴", "어깨", "불편감", "케이블 선", "전완근", "같은 선", "복압", "스탠스", "안정성"]


# (text, source_start, source_end, speaker) - speaker "q" = the person asking
# Text is corrected by hand from Whisper (see notes at bottom).
WORDS = [
 ("근데",26.29,26.89,"q"),("혹시",26.89,27.09,"q"),("케이블",27.09,27.65,"q"),("플라이도",27.65,28.05,"q"),("꿀팁",28.05,28.40,"q"),("같은",28.40,28.61,"q"),("거",28.61,28.71,"q"),("있나요?",28.71,29.23,"q"),
 ("꿀팁?",29.27,29.65,"a"),
 ("꿀팁이라고",30.47,31.43,"a"),("하면",31.43,31.93,"a"),("보통",31.93,33.43,"a"),("회원님들이",33.43,33.99,"a"),("할",33.99,34.15,"a"),("때/",34.15,34.37,"a"),
 ("가슴",34.37,35.21,"a"),("느낌보다는",35.21,35.85,"a"),("어깨나",35.85,37.05,"a"),("이런",37.05,37.25,"a"),("불편감을",37.25,37.83,"a"),("많이",37.83,38.05,"a"),("느끼는데/",38.05,38.55,"a"),
 ("그게",38.55,38.85,"a"),("이",38.85,39.73,"a"),("케이블",39.73,40.31,"a"),("선이랑",40.31,40.79,"a"),("전완근",40.79,41.93,"a"),("선이",41.93,42.69,"a"),
 ("같은",42.69,43.19,"a"),("선에서",43.19,43.59,"a"),("움직여야",43.59,44.07,"a"),("되는데/",44.07,44.33,"a"),
 ("이게",44.33,45.39,"a"),("안",45.39,45.69,"a"),("맞을",45.69,46.01,"a"),("때가",46.01,46.19,"a"),("있어요.",46.19,46.79,"a"),
 ("그래서",46.79,46.93,"a"),("그거를",46.93,47.27,"a"),("좀",47.27,47.39,"a"),("맞추고",47.39,47.93,"a"),("진행을",47.93,48.71,"a"),("하려고",48.71,48.97,"a"),("하면/",48.97,49.45,"a"),
 ("조금",49.45,50.07,"a"),("더",50.07,50.23,"a"),("가슴에/",50.23,50.63,"a"),("많은",50.63,50.85,"a"),("집중이",50.85,51.35,"a"),("될",51.35,51.51,"a"),("거예요.",51.51,53.90,"a"),
 ("몸통이",53.99,54.89,"q"),("좀",54.89,54.97,"q"),("흔들리시는/",54.97,55.51,"q"),("분들도",55.51,55.81,"q"),("있는데",55.81,56.25,"q"),
 ("복압도",56.25,57.29,"q"),("잡고",57.29,57.63,"q"),("하면",57.63,57.73,"q"),("혹시",57.73,57.91,"q"),("괜찮을까요?",57.91,58.60,"q"),
 ("복압도",58.79,59.09,"a"),("잡고",59.09,59.49,"a"),("만약에",59.49,59.93,"a"),("복압",59.93,60.21,"a"),("잡는",60.21,60.55,"a"),("게",60.55,60.65,"a"),("좀",60.65,60.81,"a"),("불편하다/",60.81,61.63,"a"),
 ("그러면/",61.63,61.95,"a"),("다리를",61.95,62.41,"a"),("앞뒤로",62.41,62.89,"a"),("해가지고",62.89,63.89,"a"),
 ("스탠스를",63.89,65.27,"a"),("좀",65.27,65.43,"a"),("넓혀서/",65.43,65.99,"a"),
 ("몸이",65.99,66.81,"a"),("흔들리는",66.81,67.51,"a"),("걸",67.51,67.63,"a"),("좀",67.63,67.73,"a"),("잡아주면",67.73,68.41,"a"),
 ("조금",68.41,68.71,"a"),("더/",68.71,68.93,"a"),("안정성",68.93,69.79,"a"),("있게",69.79,70.01,"a"),
 ("가슴",70.01,70.59,"a"),("운동에/",70.59,70.99,"a"),("집중이",70.99,71.33,"a"),("될",71.33,71.47,"a"),("거예요.",71.47,72.30,"a"),
 ("역시",72.55,73.09,"q"),("팀장님!",73.09,73.80,"q"),
]
MAX_WORDS, MAX_CHARS, GAP = 5, 15, 0.30


FONT = """
@font-face{font-family:'Pretendard';src:url('assets/fonts/Pretendard-Bold.woff2') format('woff2');font-weight:700}
@font-face{font-family:'Pretendard';src:url('assets/fonts/Pretendard-Black.woff2') format('woff2');font-weight:900}
"""
# per-layout geometry (caption box is 98px tall; its bottom stays <= 1248, the Reels safe line)
GEO = {
  "band": dict(title_top=300, title_px=74, vtop=520, vh=608, cap_y=1150, logo_top=1300, hook_top=850, fit="cover", pos="50% 50%"),
  "full": dict(title_top=300, title_px=74, vtop=0, vh=1920, cap_y=1150, logo_top=1300, hook_top=850, fit="cover", pos="50% 50%", clip="reframed-tall.mp4"),
  "fullband": dict(title_top=300, title_px=74, vtop=520, vh=1400, cap_y=1150, logo_top=1300, hook_top=545, fit="cover", pos="50% 50%", clip="reframed.mp4"),
  "big":  dict(title_top=300, title_px=64, vtop=470, vh=760, cap_y=1110, logo_top=1290, hook_top=880, fit="cover", pos="50% 50%"),
}[LAYOUT]


def src_to_out(t):
    off = 0.0
    for a, b in EDL:
        if a <= t <= b:
            return off + (t - a)
        off += b - a
    return None


TOTAL = round(sum(b - a for a, b in EDL), 3)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kw(text):
    """wrap KEYWORDS in <hl></hl> markup"""
    out = text
    for k in sorted(KEYWORDS, key=len, reverse=True):
        out = out.replace(k, f"\u0001{k}\u0002")
    return out.replace("\u0001", "<hl>").replace("\u0002", "</hl>")


def markup(t):
    return esc(t).replace("&lt;hl&gt;", '<span class="hl">').replace("&lt;/hl&gt;", "</span>")


def plain(t):
    return t.replace("<hl>", "").replace("</hl>", "")


def groups():
    gs, cur = [], []
    for w in WORDS:
        o_s, o_e = src_to_out(w[1]), src_to_out(min(w[2], EDL[-1][1]))
        if o_s is None:
            continue
        item = (w[0], o_s, o_e, w[3])
        if cur:
            prev = cur[-1]
            txt = " ".join(x[0].rstrip("/") for x in cur + [item])
            if (len(cur) >= MAX_WORDS or len(txt) > MAX_CHARS or item[1] - prev[2] >= GAP
                    or prev[0][-1] in ".?!/" or item[3] != prev[3]):
                gs.append(cur); cur = []
        cur.append(item)
    if cur:
        gs.append(cur)
    res = []
    for i, g in enumerate(gs):
        start = max(0.0, g[0][1] - 0.05)
        end = g[-1][2] + 0.08
        if i + 1 < len(gs):
            end = min(end, gs[i + 1][0][1] - 0.04)
        res.append({"text": " ".join(x[0].rstrip("/") for x in g), "words": [(x[0].rstrip("/"), round(x[1], 3)) for x in g],
                    "start": round(start, 3), "end": round(max(end, start + 0.35), 3), "q": g[0][3] == "q"})
    return res


def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(s)


# ---------------------------------------------------------------------------
# Edit state. edit.json (made by the board's 편집 tab, or by --reset-edit) is the
# source of truth when it exists; otherwise the state comes from picks.json.
# Times are seconds on the base timeline (before cuts); positions are 1080x1920 px.
# ---------------------------------------------------------------------------
def default_state():
    g = GEO
    full = LAYOUT in ("full", "fullband")
    video = ({"src": "assets/video/" + g["clip"], "edl": [[0.0, TOTAL]]} if full else {"src": SRC, "edl": [list(x) for x in EDL]})
    video.update({"top": g["vtop"], "height": g["vh"], "fit": g["fit"], "volume": 1.0})
    caps = []
    for i, c in enumerate(groups()):
        caps.append({"id": f"c{i}", "start": c["start"], "end": c["end"], "q": c["q"],
                     "words": [{"w": kw(w), "t": t} for w, t in c["words"]]})
    sfx = json.load(open(os.path.join(P, "sfx.json"))) if os.path.exists(os.path.join(P, "sfx.json")) else []
    return {
        "v": 1, "W": W, "H": H, "duration": TOTAL, "video": video, "cuts": [],
        "title": {"show": True, "lines": list(TITLE), "top": g["title_top"], "size": g["title_px"], "shadow": LAYOUT == "full"},
        "hook": {"text": HOOK["text"], "top": g["hook_top"], "size": 72, "start": HOOK["start"], "end": HOOK["end"]},
        "captions": {"style": CAPSTYLE, "top": g["cap_y"], "size": 54 if CAPSTYLE == "box" else 62, "hl": "#FFD43B", "items": caps},
        "logo": {"kind": LOGO, "top": g["logo_top"], "width": 300},
        "sfx": [{"id": s["id"], "file": s["file"], "start": s["start"], "vol": s["vol"]} for s in sfx],
    }


def sfx_dur(f):
    import subprocess
    p = os.path.join(P, "assets/sfx", f)
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:
        return 1.0


class Timeline:
    """maps base time -> output time after removing cuts"""
    def __init__(self, dur, cuts):
        cs = sorted([max(0, a), min(dur, b)] for a, b in cuts if b > a)
        merged = []
        for a, b in cs:
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        self.keep, t = [], 0.0
        for a, b in merged:
            if a > t: self.keep.append((t, a))
            t = b
        if t < dur: self.keep.append((t, dur))
        self.total = round(sum(b - a for a, b in self.keep), 3)

    def out(self, t):
        off = 0.0
        for a, b in self.keep:
            if a <= t <= b: return round(off + t - a, 3)
            off += b - a
        return None

    def span(self, s, e):
        """first/last kept output time inside [s, e], or None"""
        off, lo, hi = 0.0, None, None
        for a, b in self.keep:
            x, y = max(a, s), min(b, e)
            if y > x:
                if lo is None: lo = off + x - a
                hi = off + y - a
            off += b - a
        return None if lo is None else (round(lo, 3), round(hi, 3))


def build(E):
    TL = Timeline(E["duration"], E.get("cuts", []))
    TOT = TL.total
    V, T, HK, C, LG = E["video"], E["title"], E["hook"], E["captions"], E["logo"]
    over = V["top"] <= 0 and V["height"] >= H  # text sits on the video
    logo = {"wordmark": "assets/img/logo-wordmark.webp", "emblem": "assets/img/logo-emblem.png", "both": "assets/img/logo-wordmark.webp"}.get(LG["kind"])
    logo_html = f'<div class="logo" data-layout-ignore><img id="frame-logo" src="{logo}" alt="FOCUS FITNESS" style="width:{LG["width"]}px" /></div>' if logo else ""
    corner = ('<div class="corner" data-layout-ignore><img src="assets/img/logo-emblem.png" alt="" /></div>' if LG["kind"] == "both" else "")
    title = "\n      ".join(f'<div class="tl" id="frame-t{i}">{markup(t)}</div>' for i, t in enumerate(T["lines"]) if t.strip()) if T.get("show", True) else ""
    write(os.path.join(P, "compositions/frame.html"), f"""<template>
  <style>
    {FONT}
    #root {{ position:absolute; inset:0; font-family:'Pretendard',sans-serif; }}
    #root .title {{ position:absolute; left:0; right:0; top:{T['top']}px; text-align:center; color:#fff; }}
    #root .tl {{ font-size:{T['size']}px; font-weight:900; letter-spacing:-0.03em; line-height:1.18; {'text-shadow:0 4px 14px rgba(0,0,0,0.6);' if T.get('shadow', over) else ''} }}
    #root .hl {{ color:{C['hl']}; }}
    #root .logo {{ position:absolute; left:0; right:0; top:{LG['top']}px; display:flex; justify-content:center; }}
    #root .logo img {{ height:auto; opacity:0.95; }}
    #root .corner {{ position:absolute; right:28px; top:{V['top'] + 20 if not over else 140}px; }}
    #root .corner img {{ width:150px; height:auto; opacity:0.9; }}
  </style>
  <div id="root" data-composition-id="frame" data-width="{W}" data-height="{H}">
    <div class="title" id="frame-title">
      {title}
    </div>
    {logo_html}
    {corner}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    if (document.querySelector("#frame-title .tl")) tl.fromTo("#frame-title", {{ scale: 1.04 }}, {{ scale: 1, duration: 0.5, ease: "power2.out" }}, 0);
    window.__timelines["frame"] = tl;
  </script>
</template>
""")
    # ---- captions ----
    style, size, hlc = C["style"], C["size"], C["hl"]
    qsize = round(size * 0.87)
    css = {
        "outline": f"#root .cap .in {{ display:inline-block; font-size:{size}px; font-weight:900; letter-spacing:-0.02em; color:#fff; line-height:1.15; -webkit-text-stroke:2px #000; paint-order:stroke fill; text-shadow:0 3px 0 #000; }}\n    #root .cap.isq .in {{ color:#E8E8E8; font-weight:700; font-size:{qsize}px; }}\n    #root .cap .hl {{ color:{hlc}; }}",
        "box": f"#root .cap .in {{ display:inline-block; font-size:{size}px; font-weight:900; letter-spacing:-0.02em; color:#111; background:#fff; border-radius:14px; padding:8px 22px; line-height:1.2; box-shadow:0 6px 0 rgba(0,0,0,0.35); }}\n    #root .cap.isq .in {{ background:#2B2B2E; color:#fff; font-weight:700; font-size:{qsize}px; }}\n    #root .cap .hl {{ background:{hlc}; color:#111; border-radius:6px; padding:0 6px; }}",
        "karaoke": f"#root .cap .in {{ display:inline-block; font-size:{size}px; font-weight:900; letter-spacing:-0.02em; color:#fff; line-height:1.15; -webkit-text-stroke:2px #000; paint-order:stroke fill; text-shadow:0 3px 0 #000; }}\n    #root .cap.isq .in {{ color:#E8E8E8; font-weight:700; font-size:{qsize}px; }}\n    #root .cap .w {{ display:inline-block; }}\n    #root .cap .hl {{ color:inherit; }}",
    }[style]
    items, js, srt = [], [], []
    if HK.get("text"):
        sp = TL.span(HK["start"], HK["end"])
        if sp:
            hook_txt = "<br>".join(markup(x) for x in HK["text"].split("\n"))
            items.append(f'<div class="cap hook" id="cap-hook"><span class="in">{hook_txt}</span></div>')
            js.append(f'show("#cap-hook", {sp[0]}, {sp[1]}, true);')
            srt.append((sp[0], sp[1], plain(HK["text"])))
    n = 0
    for c in C["items"]:
        sp = TL.span(c["start"], c["end"])
        ws = [w for w in c["words"] if w["w"].strip()]
        if not sp or not ws:
            continue
        i = n; n += 1
        q = '<span class="q">Q</span>' if c.get("q") else ""
        if style == "karaoke":
            body = " ".join(f'<span class="w" id="cap-{i}-w{j}">{esc(plain(w["w"]))}</span>' for j, w in enumerate(ws))
            for j, w in enumerate(ws):
                a = TL.out(min(max(w["t"], c["start"]), c["end"]))
                b = TL.out(min(ws[j + 1]["t"], c["end"])) if j + 1 < len(ws) else sp[1]
                if a is None: continue
                if b is None or b < a: b = sp[1]
                js.append(f'tl.set("#cap-{i}-w{j}", {{ color: "{hlc}" }}, {max(a, sp[0])}); tl.set("#cap-{i}-w{j}", {{ color: "inherit" }}, {b});')
        else:
            body = " ".join(markup(w["w"]) for w in ws)
        items.append(f'<div class="cap{" isq" if c.get("q") else ""}" id="cap-{i}"><span class="in">{q}{body}</span></div>')
        js.append(f'show("#cap-{i}", {sp[0]}, {sp[1]}, false);')
        srt.append((sp[0], sp[1], ("Q. " if c.get("q") else "") + " ".join(plain(w["w"]) for w in ws)))
    write(os.path.join(P, "compositions/captions.html"), f"""<template>
  <style>
    {FONT}
    #root {{ position:absolute; inset:0; font-family:'Pretendard',sans-serif; }}
    #root .cap {{ position:absolute; left:0; right:0; top:{C['top']}px; height:98px; display:flex; align-items:center; justify-content:center; text-align:center; opacity:0; visibility:hidden; overflow:visible; }}
    {css}
    #root .cap .q {{ display:inline-block; -webkit-text-stroke:0; text-shadow:none; background:{hlc}; color:#111; font-size:{round(size * 0.55)}px; font-weight:900; border-radius:8px; padding:2px 12px; margin-right:14px; vertical-align:6px; }}
    #root .cap.hook {{ top:{HK['top']}px; height:250px; }}
    #root .cap.hook .in {{ font-size:{HK['size']}px; line-height:1.2; color:#fff; background:none; box-shadow:none; padding:0; -webkit-text-stroke:3px #000; paint-order:stroke fill; text-shadow:0 3px 0 #000; }}
    #root .cap.hook .hl {{ color:{hlc}; background:none; padding:0; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join("    " + x for x in items)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    function show(sel, a, b, big) {{
      tl.set(sel, {{ visibility: "visible" }}, a);
      tl.fromTo(sel, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06 }}, a);
      tl.fromTo(sel + " .in", {{ scale: (big && a > 0) ? 0.85 : (a > 0 ? 0.92 : 1) }}, {{ scale: 1, duration: big ? 0.3 : 0.14, ease: "back.out(2)" }}, a);
      tl.to(sel, {{ opacity: 0, duration: 0.06 }}, b - 0.06);
      tl.set(sel, {{ opacity: 0, visibility: "hidden" }}, b);
    }}
{chr(10).join("    " + x for x in js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
""")
    # ---- root: kept base ranges -> source pieces via the video's EDL ----
    vids, k = [], 0
    for a, b in TL.keep:
        off = 0.0
        for sa, sb in V["edl"]:
            seg_a, seg_b = off, off + (sb - sa)
            x, y = max(a, seg_a), min(b, seg_b)
            if y - x > 0.01:
                o = TL.out(x)
                vids.append(f'      <video id="clip-{k}" class="clip" src="{V["src"]}" data-start="{o}" data-duration="{round(y-x,3)}" data-media-start="{round(sa + x - seg_a,3)}" data-track-index="0" data-has-audio="true" data-volume="{V.get("volume", 1.0)}" playsinline style="position:absolute;left:0;top:{V["top"]}px;width:{W}px;height:{V["height"]}px;object-fit:{V["fit"]};object-position:50% 50%;z-index:1"></video>')
                k += 1
            off = seg_b
    aud = []
    for s in E.get("sfx", []):
        o = TL.out(s["start"])
        if o is None: continue
        d = round(min(sfx_dur(s["file"]), TOT - o), 3)
        aud.append(f'      <audio id="sfx-{s["id"]}" class="clip" src="assets/sfx/{s["file"]}" data-start="{o}" data-duration="{d}" data-track-index="4" data-volume="{s["vol"]}"></audio>')
    write(os.path.join(P, "index.html"), f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #bg {{ position:absolute; inset:0; background:#000; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="{W}" data-height="{H}">
      <div id="bg"></div>
{chr(10).join(vids)}
      <div id="frame" data-composition-id="frame" data-composition-src="compositions/frame.html" data-start="0" data-duration="{TOT}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOT}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:3"></div>
{chr(10).join(aud)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    write(os.path.join(P, "subtitles.srt"), "\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(srt)))
    print(f"ok: {TOT}s (base {E['duration']}s, {len(E.get('cuts', []))} cuts), {n} captions, {len(aud)} sfx")


EDIT = os.path.join(P, "edit.json")
if "--reset-edit" in sys.argv or not os.path.exists(EDIT):
    state = default_state()
    if "--reset-edit" in sys.argv:
        json.dump(state, open(EDIT, "w"), ensure_ascii=False, indent=1)
        print("wrote edit.json from picks", PICKS)
else:
    state = json.load(open(EDIT))
    print("using edit.json")
build(state)

# Whisper corrections applied by hand (check these with the trainer):
#   전환경 -> 전완근, 스탠트 -> 스탠스, 몸뚱이 -> 몸통이, 있는지 -> 있는데,
#   "될 거다. 가 될 것 같아요" -> "될 거예요.", "이준장님" -> "팀장님!" (uncertain)
