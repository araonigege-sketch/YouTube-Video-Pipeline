"""The Football Telly logo (owner's 2026-12-09 design, brand_src/logo_2026-12-09.jpg) redrawn as SVG.

Every part has a class so the sting can switch the telly on piece by piece:
  .lg-body  .lg-ant (antenna rods + balls)  .lg-screen (green glass)  .lg-sky (stadium haze)  .lg-flood (two lights)
  .lg-line (pitch markings, drawn with stroke-dashoffset)  .lg-spot (centre spot)  .lg-knob  .lg-dial (knob pointers)
  .lg-slat (five speaker slats)  .lg-glare  .lg-shine (a gold sweep across the body, moved by the sting)
Coordinates are the source image's (1024 x 1024 canvas); the drawing spans x 225-800, y 230-752.
"""

GOLD = ("#F2C04A", "#E0A532", "#C98A1E")


def svg(uid: str = "lg", cls: str = "lg") -> str:
    g = f"{uid}-"
    lines = [
        "M313,473 L609,473 L643,663 L275,663 Z",           # touchlines and goal lines
        "M459,473 L459,663",                                # halfway line
        "M297,522 L357,522 L343,607 L282,607",              # left penalty box
        "M623,522 L563,522 L577,607 L640,607",              # right penalty box
    ]
    stripes = "".join(f'<rect x="{276 + i * 46}" y="470" width="23" height="215" fill="#ffffff" opacity=".06"/>'
                      for i in range(8))
    slats = "".join(f'<rect class="lg-slat" x="678" y="{577 + i * 21}" width="62" height="9" rx="4.5" fill="#8C6A28"/>'
                    for i in range(5))
    path_d = "".join(f'<path class="lg-line" d="{d}" pathLength="1"/>' for d in lines)
    return f'''<svg class="{cls}" viewBox="200 210 625 570" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="{g}gold" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{GOLD[0]}"/><stop offset=".5" stop-color="{GOLD[1]}"/><stop offset="1" stop-color="{GOLD[2]}"/></linearGradient>
 <linearGradient id="{g}panel" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#1B1F26"/><stop offset="1" stop-color="#101318"/></linearGradient>
 <linearGradient id="{g}pitch" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2E8A4C"/><stop offset=".45" stop-color="#23803F"/><stop offset="1" stop-color="#1A6E35"/></linearGradient>
 <radialGradient id="{g}sky" cx=".5" cy="0" r=".9">
  <stop offset="0" stop-color="#9BB59A" stop-opacity=".55"/><stop offset="1" stop-color="#3E6B4C" stop-opacity="0"/></radialGradient>
 <radialGradient id="{g}knob" cx=".4" cy=".35" r=".7">
  <stop offset="0" stop-color="#FFD873"/><stop offset=".6" stop-color="{GOLD[1]}"/><stop offset="1" stop-color="#A8711A"/></radialGradient>
 <linearGradient id="{g}shine" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#FFF3C8" stop-opacity=".85"/>
  <stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <radialGradient id="{g}vig" cx=".5" cy=".45" r=".75">
  <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
 <radialGradient id="{g}flood" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FFF6D8" stop-opacity=".55"/><stop offset="1" stop-color="#FFF6D8" stop-opacity="0"/></radialGradient>
 <clipPath id="{g}bodyclip"><rect x="232" y="350" width="560" height="385" rx="46"/></clipPath>
 <clipPath id="{g}screenclip"><rect x="277" y="399" width="364" height="283" rx="24"/></clipPath>
</defs>
<g class="lg-ant" fill="url(#{g}gold)" stroke="url(#{g}gold)">
 <path d="M411,250 L487,333 M613,250 L537,333" stroke-width="9" stroke-linecap="round" fill="none"/>
 <circle class="lg-ball" cx="411" cy="250" r="14" stroke="none"/><circle class="lg-ball" cx="613" cy="250" r="14" stroke="none"/>
 <path d="M464,352 Q466,322 512,322 Q558,322 560,352 Z" stroke="none"/>
</g>
<g class="lg-body">
 <rect x="316" y="725" width="68" height="25" rx="8" fill="url(#{g}gold)"/>
 <rect x="640" y="725" width="68" height="25" rx="8" fill="url(#{g}gold)"/>
 <rect x="232" y="350" width="560" height="385" rx="46" fill="url(#{g}gold)"/>
 <rect x="250" y="368" width="524" height="349" rx="32" fill="url(#{g}panel)"/>
 <rect x="268" y="390" width="382" height="301" rx="30" fill="#0B0D10" stroke="#2C2A26" stroke-width="3"/>
</g>
<g class="lg-screen" clip-path="url(#{g}screenclip)">
 <rect x="277" y="399" width="364" height="283" fill="url(#{g}pitch)"/>
 <rect class="lg-sky" x="277" y="399" width="364" height="72" fill="url(#{g}sky)"/>
 <rect x="277" y="399" width="364" height="72" fill="#5E7F68" opacity=".35"/>
 {stripes}
 <g class="lg-flood"><ellipse cx="326" cy="418" rx="70" ry="44" fill="url(#{g}flood)"/></g>
 <g class="lg-flood"><ellipse cx="592" cy="418" rx="70" ry="44" fill="url(#{g}flood)"/></g>
 <g class="lg-flood" fill="#F4F1E0"><rect x="310" y="410" width="33" height="7" rx="3.5"/><rect x="315" y="421" width="23" height="4" rx="2" opacity=".7"/></g>
 <g class="lg-flood" fill="#F4F1E0"><rect x="576" y="410" width="33" height="7" rx="3.5"/><rect x="581" y="421" width="23" height="4" rx="2" opacity=".7"/></g>
 <g fill="none" stroke="#F4F6EE" stroke-width="3.2" stroke-linejoin="round">
  {path_d}
  <ellipse class="lg-line" cx="459" cy="562" rx="47" ry="26" pathLength="1"/>
 </g>
 <circle class="lg-spot" cx="459" cy="562" r="6" fill="#F4F6EE"/>
 <rect x="277" y="399" width="364" height="283" fill="url(#{g}vig)"/>
 <rect class="lg-glare" x="277" y="399" width="364" height="283" fill="url(#{g}sky)" opacity=".25"/>
</g>
<g class="lg-knobs">
 <circle cx="709" cy="443" r="30" fill="#0C0E11"/><circle class="lg-knob" cx="709" cy="443" r="25" fill="url(#{g}knob)"/>
 <path class="lg-dial" d="M709,443 L709,425" stroke="#1A1408" stroke-width="4" stroke-linecap="round"/>
 <circle cx="709" cy="520" r="30" fill="#0C0E11"/><circle class="lg-knob" cx="709" cy="520" r="25" fill="url(#{g}knob)"/>
 <path class="lg-dial" d="M709,520 L696,509" stroke="#1A1408" stroke-width="4" stroke-linecap="round"/>
</g>
<g class="lg-slats">{slats}</g>
<g clip-path="url(#{g}bodyclip)"><rect class="lg-shine" x="-260" y="330" width="200" height="430" fill="url(#{g}shine)"
 transform="skewX(-20)" opacity="0"/></g>
</svg>'''


if __name__ == "__main__":
    import sys
    from pathlib import Path
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "logo.svg")
    out.write_text(svg().replace('class="lg"', 'class="lg" width="1024" height="934" style="background:#0E0F0C"'))
    print(out)
