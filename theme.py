"""Tema kustom pertambangan: senja di area tambang, kuning alat berat, karat, arang."""
import plotly.graph_objects as go
import plotly.io as pio

ARANG, EMAS, TEMBAGA = "#2B2D42", "#F2B705", "#B5523B"
PALET = [TEMBAGA, "#E09F1F", ARANG, "#5F7A76", "#8D6A4F", "#A8A29A"]
SKALA = [[0, "#FBF3E0"], [0.35, EMAS], [0.7, TEMBAGA], [1, ARANG]]

CSS = """<style>
h1,h2,h3,.angka {font-family:'Arial Narrow','Roboto Condensed',sans-serif !important;}
.stApp {background:linear-gradient(180deg,#F6E7CC,#E9E4DC 420px);}
[data-testid="stSidebar"] {border-right:10px solid; border-image:repeating-linear-gradient(45deg,#F2B705 0 14px,#2B2D42 14px 28px) 10;}
.banner {position:relative; border:3px solid #2B2D42; border-radius:18px 18px 0 0; overflow:hidden;}
.banner img {width:100%; display:block;}
.judul {background:#2B2D42; padding:.8rem 1.2rem;}
.judul h1 {color:#fff; font-size:1.9rem; padding:0;} .judul p {color:#F2B705; margin:0;}
.pita {overflow:hidden; background:#F2B705; color:#2B2D42; font-weight:700; padding:.45rem 0; border-radius:0 0 18px 18px; margin-bottom:1rem;}
.pita>div {display:flex; width:max-content; animation:geser 40s linear infinite;}
.pita span {padding:0 1.6rem; white-space:nowrap;}
.deret {display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:1rem; margin-bottom:1rem;}
.kartu {background:#fff; border:2px solid #2B2D42; border-radius:14px; padding:.9rem 1.1rem; box-shadow:5px 5px 0 #B5523B;
  animation:jatuh .7s cubic-bezier(.3,1.6,.5,1) backwards; transition:transform .2s;}
.kartu:hover {transform:translateY(-6px) rotate(-1deg);}
.kartu p {margin:0;}
.rel {height:8px; background:#eee3cc; border-radius:8px; margin-top:.5rem; overflow:hidden;}
.rel div {height:100%; background:#F2B705; animation:isi 1.6s ease-out;}
@property --n {syntax:'<integer>'; initial-value:0; inherits:false;}
.angka {font-size:2.8rem; color:#B5523B; animation:hitung 1.8s ease-out; counter-reset:n var(--n);}
.angka::after {content:counter(n);}
[data-testid="stVerticalBlockBorderWrapper"] {background:#fff;}
[role="tab"] {background:#fff; border:2px solid #2B2D42; border-radius:10px; padding:0 1rem; margin-right:.4rem;}
[role="tab"][aria-selected="true"] {background:#F2B705;}
@keyframes geser {to {transform:translateX(-50%);}}
@keyframes jatuh {from {opacity:0; transform:translateY(-40px);}}
@keyframes isi {from {width:0;}}
@keyframes hitung {from {--n:0;}}
@media (prefers-reduced-motion:reduce) {.pita>div,.kartu,.rel div,.angka {animation:none;}}
</style>"""

def pasang_tema():
    pio.templates["tambang"] = go.layout.Template(layout=dict(
        font=dict(color=ARANG), colorway=PALET,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False), yaxis=dict(gridcolor="#E5DCC8"),
        margin=dict(l=10, r=10, t=30, b=10)))
    pio.templates.default = "tambang"
