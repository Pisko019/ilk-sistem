#!/usr/bin/env python3
"""Harfleri Ogreniyoruz projesinin sahne dosyalarini ve index.html'i uretir."""
import json, os, sys

PROJ = sys.argv[1]
F = 1 / 30
NAVY = "#1d1e3a"

# ----------------------------------------------------------------- karakterler
EYES = lambda a, b, y, r=15: f'''
      <g class="eye"><circle cx="{a}" cy="{y}" r="{r}" fill="{NAVY}"/><circle cx="{a+4}" cy="{y-5}" r="{r//3}" fill="#fff"/></g>
      <g class="eye"><circle cx="{b}" cy="{y}" r="{r}" fill="{NAVY}"/><circle cx="{b+4}" cy="{y-5}" r="{r//3}" fill="#fff"/></g>'''

ART = {
"ari": f'''
    <svg viewBox="0 0 400 400" width="420" height="420">
      <defs><clipPath id="sa-bodyclip"><ellipse cx="200" cy="225" rx="130" ry="100"/></clipPath></defs>
      <g class="wing" data-o="185 165"><ellipse cx="170" cy="105" rx="48" ry="72" transform="rotate(-18 170 105)" fill="#e9f8ff" stroke="#7fb8d6" stroke-width="8"/></g>
      <g class="wing" data-o="225 165"><ellipse cx="245" cy="100" rx="48" ry="72" transform="rotate(16 245 100)" fill="#e9f8ff" stroke="#7fb8d6" stroke-width="8"/></g>
      <path d="M128 140 C 115 100 95 90 82 78" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="80" cy="76" r="11" fill="{NAVY}"/>
      <path d="M160 132 C 160 96 168 80 172 64" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="173" cy="62" r="11" fill="{NAVY}"/>
      <polygon points="322,214 372,226 322,240" fill="{NAVY}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
      <ellipse cx="200" cy="225" rx="130" ry="100" fill="#FFC93C"/>
      <g clip-path="url(#sa-bodyclip)"><rect x="185" y="100" width="36" height="260" fill="{NAVY}"/><rect x="258" y="100" width="36" height="260" fill="{NAVY}"/></g>
      <ellipse cx="200" cy="225" rx="130" ry="100" fill="none" stroke="{NAVY}" stroke-width="10"/>
      {EYES(112, 152, 205)}
      <circle cx="96" cy="240" r="13" fill="#ff8fab" opacity="0.8"/>
      <path d="M108 248 Q 132 272 158 246" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
    </svg>''',
"balik": f'''
    <svg viewBox="0 0 400 400" width="420" height="420" overflow="visible">
      <g class="tail" data-o="318 205"><path d="M318 205 L388 135 Q 372 205 388 275 Z" fill="#FF6B35" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/></g>
      <path d="M150 118 Q 200 60 252 118 Z" fill="#FF6B35" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>
      <ellipse cx="190" cy="205" rx="140" ry="95" fill="#FF8C42" stroke="{NAVY}" stroke-width="10"/>
      <path d="M210 125 Q 238 205 210 285" stroke="#FFB385" stroke-width="16" fill="none" stroke-linecap="round"/>
      <path d="M262 135 Q 286 205 262 275" stroke="#FFB385" stroke-width="16" fill="none" stroke-linecap="round"/>
      <g class="eye"><circle cx="112" cy="182" r="26" fill="#fff" stroke="{NAVY}" stroke-width="7"/><circle cx="106" cy="184" r="13" fill="{NAVY}"/></g>
      <path d="M62 228 Q 80 246 100 232" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
      <circle class="bubble" cx="30" cy="190" r="16" fill="rgba(255,255,255,0.75)" stroke="#fff" stroke-width="5"/>
      <circle class="bubble" cx="22" cy="190" r="11" fill="rgba(255,255,255,0.75)" stroke="#fff" stroke-width="5"/>
      <circle class="bubble" cx="34" cy="190" r="20" fill="rgba(255,255,255,0.75)" stroke="#fff" stroke-width="5"/>
    </svg>''',
"civciv": f'''
    <svg viewBox="0 0 400 400" width="420" height="420">
      <path d="M170 345 L160 385 M160 385 L140 390 M160 385 L170 392" stroke="#FF922B" stroke-width="9" stroke-linecap="round" fill="none"/>
      <path d="M230 345 L240 385 M240 385 L220 392 M240 385 L260 390" stroke="#FF922B" stroke-width="9" stroke-linecap="round" fill="none"/>
      <path d="M190 112 Q 185 80 200 70 M205 112 Q 212 82 230 78" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
      <circle cx="200" cy="230" r="122" fill="#FFE066" stroke="{NAVY}" stroke-width="10"/>
      <g class="wing" data-o="300 220"><ellipse cx="300" cy="250" rx="38" ry="58" transform="rotate(-20 300 250)" fill="#FFD43B" stroke="{NAVY}" stroke-width="8"/></g>
      {EYES(165, 235, 205)}
      <circle cx="140" cy="242" r="14" fill="#ff8fab" opacity="0.8"/><circle cx="260" cy="242" r="14" fill="#ff8fab" opacity="0.8"/>
      <polygon points="184,232 216,232 200,258" fill="#FF922B" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
    </svg>''',
"cilek": f'''
    <svg viewBox="0 0 400 400" width="420" height="420" overflow="visible">
      <path d="M200 362 C 92 322 58 205 92 152 C 122 106 278 106 308 152 C 342 205 308 322 200 362 Z" fill="#FF4D6D" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>
      <g fill="#FFE066"><ellipse cx="130" cy="180" rx="6" ry="9"/><ellipse cx="270" cy="180" rx="6" ry="9"/><ellipse cx="150" cy="290" rx="6" ry="9"/><ellipse cx="250" cy="290" rx="6" ry="9"/><ellipse cx="200" cy="320" rx="6" ry="9"/><ellipse cx="120" cy="245" rx="6" ry="9"/><ellipse cx="280" cy="245" rx="6" ry="9"/></g>
      <path d="M200 140 L160 112 L188 118 L178 86 L200 108 L222 86 L212 118 L240 112 Z" fill="#2DC653" stroke="{NAVY}" stroke-width="8" stroke-linejoin="round"/>
      <path d="M200 108 Q 204 80 216 64" stroke="{NAVY}" stroke-width="9" fill="none" stroke-linecap="round"/>
      {EYES(170, 230, 215)}
      <path d="M176 250 Q 200 274 224 250" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
      <path class="spark" data-o="58 110" d="M58 76 Q 62 106 92 110 Q 62 114 58 144 Q 54 114 24 110 Q 54 106 58 76 Z" fill="#fff"/>
      <path class="spark" data-o="345 95" d="M345 65 Q 349 91 375 95 Q 349 99 345 125 Q 341 99 315 95 Q 341 91 345 65 Z" fill="#fff"/>
      <path class="spark" data-o="352 300" d="M352 274 Q 355 297 378 300 Q 355 303 352 326 Q 349 303 326 300 Q 349 297 352 274 Z" fill="#fff"/>
    </svg>''',
"dondurma": f'''
    <svg viewBox="0 0 400 400" width="420" height="420" overflow="visible">
      <defs><clipPath id="sd-cone"><polygon points="128,238 272,238 200,388"/></clipPath></defs>
      <polygon points="128,238 272,238 200,388" fill="#F4A261"/>
      <g clip-path="url(#sd-cone)" stroke="#C9772E" stroke-width="7"><path d="M110 260 L260 410 M140 238 L290 388 M180 238 L300 358 M290 260 L140 410 M260 238 L110 388 M220 238 L100 358"/></g>
      <polygon points="128,238 272,238 200,388" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>
      <g class="top" data-o="200 190">
        <circle cx="200" cy="138" r="66" fill="#8CE99A" stroke="{NAVY}" stroke-width="10"/>
        <g class="cherry"><path d="M200 66 Q 206 40 226 30" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="200" cy="66" r="21" fill="#E63946" stroke="{NAVY}" stroke-width="7"/><circle cx="193" cy="59" r="6" fill="#fff" opacity="0.8"/></g>
      </g>
      <path d="M118 222 Q 116 180 150 165 Q 200 150 250 165 Q 284 180 282 222 Q 282 246 262 246 Q 252 262 240 246 Q 200 252 168 246 Q 156 270 146 246 Q 118 246 118 222 Z" fill="#FF8FAB" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>
      {EYES(176, 224, 205, 13)}
      <path d="M184 226 Q 200 240 216 226" stroke="{NAVY}" stroke-width="7" fill="none" stroke-linecap="round"/>
    </svg>''',
}

# -------------------------------------------------------------- harf sahneleri
SCENES = [
    # id, buyuk, kucuk, kelime, karakter, arka plan, boing dosyasi
    ("sa", "A", "a", "ARI", "ari", "#FFD23F", "boing-1"),
    ("sb", "B", "b", "BALIK", "balik", "#4CC9F0", "boing-2"),
    ("sc", "C", "c", "CİVCİV", "civciv", "#90E39A", "boing-1"),
    ("scc", "Ç", "ç", "ÇİLEK", "cilek", "#FFB3C6", "boing-2"),
    ("sd", "D", "d", "DONDURMA", "dondurma", "#B8A1FF", "boing-1"),
]
PEAK = {"boing-1": 0.04, "boing-2": 0.159, "whoosh-short": 0.162, "pop": 0.12, "ari": 1.449,
        "blub": 0.398, "kabarcik": 0.097, "civciv": 0.525, "sparkle": 0.027, "slurp": 0.084,
        "chime": 0.418, "yasasin": 0.872}
ONSET = {"ari": 0.116, "civciv": 0.017}

ACTING = {
"ari": """
      // arı sekiz cizerek ucar, kanatlar cirpar
      tl.fromTo(P + "-art .wing", { scaleY: 1 }, { scaleY: 0.35, duration: 0.07, ease: "sine.inOut", yoyo: true, repeat: 41 }, 1.6);
      tl.to(P + "-fly", { x: 90, y: -60, duration: 0.6, ease: "sine.inOut" }, 2.5);
      tl.to(P + "-fly", { x: -90, y: -20, duration: 0.8, ease: "sine.inOut" }, 3.1);
      tl.to(P + "-fly", { x: 0, y: 0, duration: 0.6, ease: "sine.inOut" }, 3.9);""",
"balik": """
      // balik kuyrugunu sallar, uc kabarcik yukselir
      tl.fromTo(P + "-art .tail", { rotation: -14 }, { rotation: 14, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 11 }, 1.8);
      tl.fromTo(P + "-fly", { y: 0 }, { y: -18, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 5 }, 2.0);
      gsap.utils.toArray(P + "-art .bubble").forEach(function (b, i) {
        tl.fromTo(b, { y: 0, x: 0, scale: 0.3, opacity: 0 }, { y: -40, x: -20, scale: 1, opacity: 1, duration: 0.25, ease: "power2.out" }, 2.5 + i * 0.6);
        tl.to(b, { y: -300, x: -50, opacity: 0, duration: 1.1, ease: "power1.in" }, 2.75 + i * 0.6);
      });""",
"civciv": """
      // civciv iki kez ziplar, kanat cirpar
      [2.5, 3.4].forEach(function (t) {
        tl.to(P + "-fly", { y: -90, scaleY: 1.06, duration: 0.28, ease: "power2.out" }, t);
        tl.to(P + "-fly", { y: 0, scaleY: 1, duration: 0.25, ease: "power2.in" }, t + 0.28);
        tl.fromTo(P + "-fly", { scaleX: 1.12, scaleY: 0.88 }, { scaleX: 1, scaleY: 1, duration: 0.3, ease: "back.out(3)" }, t + 0.53);
      });
      tl.fromTo(P + "-art .wing", { rotation: 0 }, { rotation: -35, duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 7 }, 2.5);""",
"cilek": """
      // cilek kipir kipir oynar, uc parilti cakar
      tl.fromTo(P + "-fly", { rotation: 0 }, { rotation: 8, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 7 }, 2.4);
      gsap.utils.toArray(P + "-art .spark").forEach(function (s, i) {
        tl.fromTo(s, { scale: 0, rotation: 0 }, { scale: 1, rotation: 90, duration: 0.3, ease: "back.out(2)" }, 2.6 + i * 0.35);
        tl.to(s, { scale: 0, duration: 0.25, ease: "power2.in" }, 3.0 + i * 0.35);
      });""",
"dondurma": """
      // kiraz yukaridan duser, dondurma yalanir
      tl.fromTo(P + "-art .cherry", { y: -420, opacity: 0 }, { y: 0, opacity: 1, duration: 0.6, ease: "bounce.out" }, 2.6);
      tl.fromTo(P + "-art .top", { scaleY: 1, scaleX: 1 }, { scaleY: 0.86, scaleX: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }, 3.8);
      tl.fromTo(P + "-fly", { rotation: 0 }, { rotation: -6, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 3 }, 3.8);""",
}

def scene_sounds(start, ch, boing, nword):
    s = []
    s.append(("whoosh-short", start + 0.28 + F - PEAK["whoosh-short"], 0.45))
    s.append((boing, start + 0.35 + 0.364 + F - PEAK[boing], 0.8))
    art = start + 1.72 + F
    if ch == "ari":
        s.append(("ari", start + 1.6 - ONSET["ari"], 0.55))
    elif ch == "balik":
        s.append(("blub", art - PEAK["blub"], 0.7))
        for i in range(3):
            s.append(("kabarcik", start + 2.5 + i * 0.6 + F - PEAK["kabarcik"], 0.75 - i * 0.08))
    elif ch == "civciv":
        s.append(("civciv", start + 1.6 - ONSET["civciv"], 0.7))
        s.append(("civciv", start + 3.4 - ONSET["civciv"], 0.5))
    elif ch == "cilek":
        s.append(("pop", art - PEAK["pop"], 0.7))
        s.append(("sparkle", start + 2.6 + 0.1 + F - PEAK["sparkle"], 0.45))
    elif ch == "dondurma":
        s.append(("pop", art - PEAK["pop"], 0.7))
        s.append(("boing-2", start + 2.6 + 0.6 * 0.364 + F - PEAK["boing-2"], 0.6))
        s.append(("slurp", start + 3.8 + F - PEAK["slurp"], 0.9))
    s.append(("pop", start + 2.2 + 0.45 / 3.5 + F - PEAK["pop"], 0.5))
    return s

def letter_scene(sid, up, low, word, ch, bg):
    P = "#" + sid
    letters = "".join(
        f'<span class="w-ch{" w-first" if i == 0 else ""}">{c}</span>' for i, c in enumerate(word))
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    {P}-stage {{
      position: absolute; inset: 0;
      background-color: {bg};
      background-image: radial-gradient(rgba(255,255,255,0.28) 14px, transparent 15px);
      background-size: 120px 120px;
      font-family: "Nunito", sans-serif;
      color: {NAVY};
    }}
    {P}-big {{
      position: absolute; left: 0; top: 290px; width: 1080px; height: 390px;
      display: flex; align-items: flex-end; justify-content: center; gap: 18px;
      font-weight: 900; line-height: 1;
    }}
    {P}-up {{ display: inline-block; font-size: 340px; text-shadow: 0 16px 0 rgba(255,255,255,0.55); }}
    {P}-low {{ display: inline-block; font-size: 210px; margin-bottom: 16px; text-shadow: 0 12px 0 rgba(255,255,255,0.55); }}
    {P}-blob {{
      position: absolute; left: 300px; top: 660px; width: 480px; height: 480px;
      border-radius: 50%; background: rgba(255,255,255,0.5);
    }}
    {P}-fly {{ position: absolute; left: 350px; top: 700px; width: 380px; height: 380px; }}
    {P}-art {{ width: 380px; height: 380px; }}
    {P}-art svg {{ width: 380px; height: 380px; }}
    {P}-word {{
      position: absolute; left: 0; top: 1098px; width: 1080px; height: 120px;
      display: flex; justify-content: center; gap: 4px;
      font-size: 92px; font-weight: 900; line-height: 120px; letter-spacing: 0.02em;
    }}
    {P}-word .w-ch {{ display: inline-block; }}
    {P}-word .w-first {{ background: #fff; border-radius: 24px; padding: 0 14px; margin-right: 6px; }}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div id="{sid}-stage">
      <div id="{sid}-big"><span id="{sid}-up">{up}</span><span id="{sid}-low">{low}</span></div>
      <div id="{sid}-blob" data-layout-ignore></div>
      <div id="{sid}-fly" data-layout-allow-overflow><div id="{sid}-art">{ART[ch]}
      </div></div>
      <div id="{sid}-word">{letters}</div>
    </div>
  </div>
  <script>
    (function () {{
      const P = "{P}";
      const tl = gsap.timeline({{ paused: true }});
      // SVG parcalari kendi baglanti noktasi etrafinda donsun
      gsap.utils.toArray(P + "-art [data-o]").forEach(function (el) {{ gsap.set(el, {{ svgOrigin: el.getAttribute("data-o") }}); }});
      // daire seklinde acilarak gelir
      tl.fromTo(P + "-stage", {{ clipPath: "circle(0% at 50% 40%)" }}, {{ clipPath: "circle(140% at 50% 40%)", duration: 0.55, ease: "power2.inOut" }}, 0);
      // buyuk harf yukaridan duser ve ziplar
      tl.fromTo(P + "-up", {{ y: -1300, rotation: -12 }}, {{ y: 0, rotation: 0, duration: 1.0, ease: "bounce.out" }}, 0.35);
      tl.fromTo(P + "-low", {{ scale: 0, transformOrigin: "50% 100%" }}, {{ scale: 1, duration: 0.5, ease: "back.out(2)" }}, 1.05);
      // karakter pit diye belirir
      tl.fromTo(P + "-blob", {{ scale: 0 }}, {{ scale: 1, duration: 0.5, ease: "power3.out" }}, 1.45);
      tl.fromTo(P + "-art", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 1.1, ease: "elastic.out(1, 0.55)" }}, 1.6);
      // kelime harf harf
      gsap.utils.toArray(P + "-word .w-ch").forEach(function (el, i) {{
        tl.fromTo(el, {{ scale: 0, y: 40 }}, {{ scale: 1, y: 0, duration: 0.45, ease: "back.out(2.5)" }}, 2.2 + i * 0.08);
      }});
{ACTING[ch]}
      // goz kirpma
      tl.fromTo(P + "-art .eye", {{ scaleY: 1 }}, {{ scaleY: 0.1, duration: 0.08, ease: "power1.in", yoyo: true, repeat: 1, transformOrigin: "50% 50%" }}, 4.3);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
'''

INTRO = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #in-stage {{ position: absolute; inset: 0; background: #FFF3D6; font-family: "Nunito", sans-serif; color: {NAVY}; }}
    #in-title {{ position: absolute; left: 0; top: 330px; width: 1080px; text-align: center; font-weight: 900; line-height: 1.05; }}
    .in-w {{ display: block; }}
    #in-w1 {{ font-size: 112px; color: #E8590C; }}
    #in-w2 {{ font-size: 104px; color: #7B61FF; }}
    #in-tiles {{ position: absolute; left: 0; top: 650px; width: 1080px; display: flex; justify-content: center; gap: 22px; }}
    .in-tile {{
      width: 118px; height: 130px; border-radius: 28px; border: 8px solid {NAVY};
      display: flex; align-items: center; justify-content: center;
      font-size: 84px; font-weight: 900; color: {NAVY};
      box-shadow: 0 10px 0 {NAVY};
    }}
    #in-rainbow {{ position: absolute; left: 90px; top: 1180px; width: 900px; height: 480px; }}
  </style>
  <div id="root" data-composition-id="intro" data-width="1080" data-height="1920">
    <div id="in-stage">
      <svg id="in-rainbow" viewBox="0 0 900 480" data-layout-ignore>
        <path class="arc" d="M30 470 A420 420 0 0 1 870 470" stroke="#FF4D6D" stroke-width="44" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M80 470 A370 370 0 0 1 820 470" stroke="#FFB13B" stroke-width="44" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M130 470 A320 320 0 0 1 770 470" stroke="#FFE066" stroke-width="44" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M180 470 A270 270 0 0 1 720 470" stroke="#5FD068" stroke-width="44" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M230 470 A220 220 0 0 1 670 470" stroke="#4CC9F0" stroke-width="44" fill="none" stroke-linecap="round"/>
        <path class="arc" d="M280 470 A170 170 0 0 1 620 470" stroke="#7B61FF" stroke-width="44" fill="none" stroke-linecap="round"/>
      </svg>
      <div id="in-title"><span id="in-w1" class="in-w">HARFLERİ</span><span id="in-w2" class="in-w">ÖĞRENELİM!</span></div>
      <div id="in-tiles">
        <span class="in-tile" style="background:#FFD23F">A</span>
        <span class="in-tile" style="background:#4CC9F0">B</span>
        <span class="in-tile" style="background:#90E39A">C</span>
        <span class="in-tile" style="background:#FFB3C6">Ç</span>
        <span class="in-tile" style="background:#B8A1FF">D</span>
      </div>
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      // gokkusagi cizilir
      gsap.utils.toArray("#in-rainbow .arc").forEach(function (a, i) {{
        tl.fromTo(a, {{ strokeDasharray: 1400, strokeDashoffset: 1400 }}, {{ strokeDashoffset: 0, duration: 0.9, ease: "power2.out" }}, 0.1 + i * 0.08);
      }});
      // baslik kelime kelime
      tl.fromTo("#in-w1", {{ scale: 0.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.55, ease: "back.out(2.2)" }}, 0.15);
      tl.fromTo("#in-w2", {{ scale: 0.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.55, ease: "back.out(2.2)" }}, 0.6);
      // harf kutulari dalga gibi ziplar
      gsap.utils.toArray("#in-tiles .in-tile").forEach(function (t, i) {{
        tl.to(t, {{ y: -70, rotation: (i % 2 ? 8 : -8), duration: 0.22, ease: "power2.out" }}, 1.3 + i * 0.1);
        tl.to(t, {{ y: 0, rotation: 0, duration: 0.3, ease: "bounce.out" }}, 1.52 + i * 0.1);
      }});
      window.__timelines["intro"] = tl;
    }})();
  </script>
</template>
'''

OUTRO = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #out-stage {{
      position: absolute; inset: 0; background: #7B61FF;
      background-image: radial-gradient(rgba(255,255,255,0.14) 14px, transparent 15px); background-size: 120px 120px;
      font-family: "Nunito", sans-serif;
    }}
    #out-title {{ position: absolute; left: 0; top: 560px; width: 1080px; text-align: center; font-size: 150px; font-weight: 900; color: #fff; text-shadow: 0 12px 0 {NAVY}; }}
    #out-sub {{ position: absolute; left: 0; top: 790px; width: 1080px; text-align: center; font-size: 56px; font-weight: 800; color: #FFE066; }}
    .out-star {{ position: absolute; left: 490px; top: 620px; width: 100px; height: 100px; }}
  </style>
  <div id="root" data-composition-id="outro" data-width="1080" data-height="1920">
    <div id="out-stage">
      <svg class="out-star" viewBox="0 0 100 100" data-layout-ignore><polygon points="50,4 62,36 96,38 69,59 79,93 50,74 21,93 31,59 4,38 38,36" fill="#FFE066" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="out-star" viewBox="0 0 100 100" data-layout-ignore><polygon points="50,4 62,36 96,38 69,59 79,93 50,74 21,93 31,59 4,38 38,36" fill="#FF8FAB" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="out-star" viewBox="0 0 100 100" data-layout-ignore><polygon points="50,4 62,36 96,38 69,59 79,93 50,74 21,93 31,59 4,38 38,36" fill="#90E39A" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="out-star" viewBox="0 0 100 100" data-layout-ignore><polygon points="50,4 62,36 96,38 69,59 79,93 50,74 21,93 31,59 4,38 38,36" fill="#4CC9F0" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></svg>
      <svg class="out-star" viewBox="0 0 100 100" data-layout-ignore><polygon points="50,4 62,36 96,38 69,59 79,93 50,74 21,93 31,59 4,38 38,36" fill="#FFD23F" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/></svg>
      <div id="out-title">AFERİN!</div>
      <div id="out-sub">Yeni harflerde görüşürüz!</div>
    </div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#out-stage", {{ clipPath: "circle(0% at 50% 40%)" }}, {{ clipPath: "circle(140% at 50% 40%)", duration: 0.55, ease: "power2.inOut" }}, 0);
      tl.fromTo("#out-title", {{ scale: 0, rotation: -8 }}, {{ scale: 1, rotation: 0, duration: 0.7, ease: "elastic.out(1, 0.5)" }}, 0.4);
      const pos = [[-330, -240], [320, -260], [-360, 260], [350, 230], [0, -420]];
      gsap.utils.toArray(".out-star").forEach(function (s, i) {{
        tl.fromTo(s, {{ x: 0, y: 0, scale: 0, rotation: 0 }}, {{ x: pos[i][0], y: pos[i][1], scale: 1.2, rotation: 200, duration: 0.8, ease: "expo.out" }}, 0.45 + i * 0.04);
      }});
      tl.fromTo("#out-sub", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, 0.9);
      window.__timelines["outro"] = tl;
    }})();
  </script>
</template>
'''

# ------------------------------------------------------------------- yazdir
os.makedirs(f"{PROJ}/compositions", exist_ok=True)
open(f"{PROJ}/compositions/intro.html", "w").write(INTRO)
open(f"{PROJ}/compositions/outro.html", "w").write(OUTRO)

hosts, sounds = [], []
hosts.append(("intro", 0, 3.5, 0))
sounds += [("sparkle", 0.0, 0.4),
           ("pop", 0.15 + 0.55 * 0.3 + F - PEAK["pop"], 0.6),
           ("pop", 0.6 + 0.55 * 0.3 + F - PEAK["pop"], 0.65),
           ("boing-2", 1.52 + 0.3 * 0.364 + F - PEAK["boing-2"], 0.5)]
starts = [3.0, 8.0, 13.0, 18.0, 23.0]
for i, (sid, up, low, word, ch, bg, boing) in enumerate(SCENES):
    open(f"{PROJ}/compositions/{sid}.html", "w").write(letter_scene(sid, up, low, word, ch, bg))
    st = starts[i]
    dur = 5.5 if i < 4 else 4.6
    hosts.append((sid, st, dur, 1 if i % 2 == 0 else 0))
    sounds += scene_sounds(st, ch, boing, len(word))
hosts.append(("outro", 27.0, 3.0, 0))
sounds += [("whoosh-short", 27.0 + 0.28 + F - PEAK["whoosh-short"], 0.45),
           ("chime", 27.0 + 0.5 + F - PEAK["chime"], 0.8),
           ("yasasin", 27.0 + 0.75 + F - PEAK["yasasin"], 0.8),
           ("sparkle", 27.0 + 0.5 + F - PEAK["sparkle"], 0.35)]

# sesleri cakismayan seritlere dagit
sounds.sort(key=lambda s: s[1])
lane_end = {}
DUR = {"boing-1": 0.81, "boing-2": 1.12, "whoosh-short": 0.6, "pop": 0.76, "ari": 2.56, "blub": 1.28,
       "kabarcik": 0.47, "civciv": 1.8, "sparkle": 1.83, "slurp": 0.57, "chime": 2.53, "yasasin": 2.46}
audio_tags = []
for n, (f, st, vol) in enumerate(sounds):
    st = max(0.0, round(st, 3))
    d = round(min(DUR[f], 30 - st - 0.01), 3)
    lane = 10
    while lane_end.get(lane, -1) > st:
        lane += 1
    lane_end[lane] = st + d
    audio_tags.append(f'      <audio id="sfx-{n+1:02d}-{f}" class="clip" src="assets/sfx/{f}.mp3" data-start="{st}" data-duration="{d}" data-volume="{vol}" data-track-index="{lane}"></audio>')

host_tags = []
for z, (sid, st, dur, lane) in enumerate(hosts):
    host_tags.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{dur}" data-track-index="{lane}" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index:{z+1}"></div>''')

INDEX = f'''<!doctype html>
<html lang="tr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #FFF3D6; }}
      #root {{ width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="30"
      data-width="1080" data-height="1920">
{chr(10).join(host_tags)}

      <!-- Ses efektleri: kaynaklar ve lisanslar assets/sfx/CREDITS.md -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open(f"{PROJ}/index.html", "w").write(INDEX)
print(len(hosts), "sahne,", len(audio_tags), "ses")
