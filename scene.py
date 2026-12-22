"""Ilustrasi tambang beranimasi (SVG buatan sendiri, animasi CSS)."""
import base64

def _roda(x, y, r):
    return (f'<g transform="translate({x} {y})"><g class="putar"><circle r="{r}" fill="#1d1f23"/>'
            f'<path d="M-{r-4} 0H{r-4}M0 -{r-4}V{r-4}" stroke="#c9ced6" stroke-width="3"/></g></g>')

def _gigi(x, y, r, kelas):
    return (f'<g transform="translate({x} {y})"><g class="{kelas}" fill="none" stroke="#F2B705">'
            f'<circle r="{r}" stroke-width="9" stroke-dasharray="7 6"/><circle r="{r-9}" stroke-width="4"/></g></g>')

def pemandangan():
    debu = "".join(f'<circle class="debu" style="animation-delay:{i*.5}s" cx="{392+i*14}" cy="222" r="9" fill="#e9c9a0"/>' for i in range(4))
    batu = "".join(f'<path class="batu" style="animation-delay:-{i*.8}s" d="M606 205l9-8 8 6-4 9-10 0z" fill="#3b3f46"/>' for i in range(5))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260">
<style>
.putar{{animation:p 1.2s linear infinite}} .pelan{{animation:p 9s linear infinite}} .balik{{animation:p 6s linear infinite reverse}}
.lengan{{animation:gali 3.2s ease-in-out infinite}} .ember{{animation:keruk 3.2s ease-in-out infinite}}
.truk{{animation:jalan 11s linear infinite}} .debu{{animation:naik 2s ease-out infinite;opacity:0}}
.batu{{animation:ban 4s linear infinite}} .lampu{{animation:kedip .9s steps(2) infinite}}
@keyframes p{{to{{transform:rotate(360deg)}}}}
@keyframes gali{{0%,100%{{transform:rotate(-14deg)}}50%{{transform:rotate(16deg)}}}}
@keyframes keruk{{0%,100%{{transform:rotate(25deg)}}50%{{transform:rotate(-35deg)}}}}
@keyframes jalan{{from{{transform:translateX(960px)}}to{{transform:translateX(-200px)}}}}
@keyframes naik{{0%{{opacity:.8;transform:translateY(0)}}100%{{opacity:0;transform:translateY(-45px)}}}}
@keyframes ban{{from{{transform:translate(0,0)}}to{{transform:translate(200px,-75px)}}}}
@keyframes kedip{{50%{{opacity:.2}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><linearGradient id="l" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#2b2d42"/><stop offset=".6" stop-color="#b5523b"/><stop offset="1" stop-color="#f2a541"/></linearGradient></defs>
<rect width="900" height="260" fill="url(#l)"/><circle cx="470" cy="150" r="46" fill="#ffd166"/>
<path d="M0 185L130 80l70 55 90-75 130 125 120-60 110 60 110-105 140 105v75H0z" fill="#5b3a3a"/>
<path d="M0 215l150-45 160 45z" fill="#7a4a35"/><rect y="215" width="900" height="45" fill="#2f2a28"/>
<path d="M600 215L800 140" stroke="#c9ced6" stroke-width="8"/>{batu}
{_gigi(785,62,34,"pelan")}{_gigi(835,96,22,"balik")}
<rect x="190" y="198" width="140" height="26" rx="13" fill="#1d1f23"/>{_roda(205,211,11)}{_roda(260,211,11)}{_roda(315,211,11)}
<path d="M200 198v-38h50v-30h45l18 68z" fill="#F2B705"/><path d="M258 138h30l10 30h-40z" fill="#9fd3e8"/>
<circle class="lampu" cx="270" cy="124" r="6" fill="#ff4d3d"/>
<g transform="translate(305 172)"><g class="lengan"><path d="M0 0L62-62" stroke="#F2B705" stroke-width="16" stroke-linecap="round"/>
<g transform="translate(62 -62)"><path d="M0 0L38 74" stroke="#e0a200" stroke-width="11" stroke-linecap="round"/>
<g transform="translate(38 74)"><g class="ember"><path d="M-6-4h34l-6 26q-18 10-30-4z" fill="#c9ced6"/></g></g></g></g></g>
{debu}
<g class="truk"><path d="M20 180h95l-10 36H30z" fill="#d9662c"/><path d="M28 180q18-26 40-10 20-18 40 10z" fill="#3b3f46"/>
<path d="M-32 216v-40h30l18 14v26z" fill="#F2B705"/><path d="M-26 182h20l10 10h-30z" fill="#9fd3e8"/>
{_roda(-10,224,14)}{_roda(50,224,14)}{_roda(88,224,14)}</g>
</svg>'''
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
