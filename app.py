import pandas as pd
import plotly.express as px
import streamlit as st
from scene import pemandangan
from theme import CSS, PALET, SKALA, TEMBAGA, EMAS, pasang_tema

JUDUL = "Jumlah Izin Pertambangan yang Terbit Berdasarkan Komoditas di Jawa Barat"
st.set_page_config(page_title="Izin Pertambangan Jawa Barat", page_icon="⛏️", layout="wide")
pasang_tema()
st.markdown(CSS, unsafe_allow_html=True)

# Titik tengah perkiraan tiap kabupaten/kota (lintang, bujur)
KOORD = {3201:(-6.48,106.83),3202:(-7.07,106.71),3203:(-7.13,107.16),3204:(-7.10,107.61),
3205:(-7.38,107.77),3206:(-7.50,108.14),3207:(-7.28,108.41),3208:(-6.98,108.48),
3209:(-6.76,108.48),3210:(-6.84,108.23),3211:(-6.84,107.98),3212:(-6.45,108.17),
3213:(-6.57,107.76),3214:(-6.56,107.44),3215:(-6.26,107.41),3216:(-6.25,107.15),
3217:(-6.90,107.42),3218:(-7.68,108.55),3271:(-6.60,106.80),3272:(-6.92,106.93),
3273:(-6.91,107.61),3274:(-6.73,108.55),3275:(-6.24,106.99),3276:(-6.40,106.82),
3277:(-6.88,107.54),3278:(-7.35,108.22),3279:(-7.37,108.54)}

@st.cache_data
def muat_data():
    d = pd.read_csv("data/izin_tambang_jabar.csv")
    d = d.rename(columns={"jumlah_izin_usaha_terbit": "izin"})
    d["komoditas"] = d["jenis_komoditas"].str.title()
    d["wilayah"] = (d["nama_kabupaten_kota"].str.title()
                    .str.replace("Kabupaten", "Kab.", regex=False))
    d["lat"] = d["kode_kabupaten_kota"].map(lambda k: KOORD[k][0])
    d["lon"] = d["kode_kabupaten_kota"].map(lambda k: KOORD[k][1])
    return d

def bagian(judul, ringkasan, fig):
    with st.container(border=True):
        st.subheader(judul)
        st.caption(ringkasan)
        st.plotly_chart(fig, width="stretch")

df = muat_data()

# ---------- Filter ----------
st.sidebar.header("Filter")
awal_th, akhir_th = int(df.tahun.min()), int(df.tahun.max())
th = st.sidebar.slider("Rentang tahun", awal_th, akhir_th, (awal_th, 2024))
st.sidebar.caption("Data 2025 jauh lebih kecil, kemungkinan belum lengkap.")
kom = st.sidebar.multiselect("Komoditas (kosong = semua)", sorted(df.komoditas.unique()))
wil = st.sidebar.multiselect("Kabupaten/Kota (kosong = semua)", sorted(df.wilayah.unique()))
n = st.sidebar.slider("Jumlah komoditas teratas pada grafik", 3, 6, 5)

f = df[df.tahun.between(*th)]
if kom:
    f = f[f.komoditas.isin(kom)]
if wil:
    f = f[f.wilayah.isin(wil)]
total = int(f.izin.sum())
if total == 0:
    st.warning("Tidak ada izin terbit untuk filter ini.")
    st.stop()

per_kom = f.groupby("komoditas").izin.sum().sort_values(ascending=False)
per_wil = f.groupby("wilayah").izin.sum().sort_values(ascending=False)

# ---------- Banner, pita komoditas, kartu ----------
st.markdown(f'<div class="banner"><img src="{pemandangan()}" alt="Ilustrasi tambang bergerak">'
            f'<div class="judul"><h1>{JUDUL}</h1><p>Periode {th[0]}–{th[1]}</p></div></div>',
            unsafe_allow_html=True)
pita = "".join(f"<span>⛏ {k}: {int(v)} izin</span>" for k, v in per_kom[per_kom > 0].items())
st.markdown(f'<div class="pita"><div>{pita}{pita}</div></div>', unsafe_allow_html=True)

kartu = [("Total izin terbit", total, "izin usaha", 100),
         ("Komoditas teratas", int(per_kom.iloc[0]), per_kom.index[0], per_kom.iloc[0] / total * 100),
         ("Wilayah teratas", int(per_wil.iloc[0]), per_wil.index[0], per_wil.iloc[0] / total * 100),
         ("Wilayah berizin", int((per_wil > 0).sum()), "dari 27 kabupaten/kota", (per_wil > 0).sum() / 27 * 100)]
st.markdown('<div class="deret">' + "".join(
    f'<div class="kartu" style="animation-delay:{i * .15:.2f}s"><p>{label}</p>'
    f'<div class="angka" style="--n:{nilai}" role="img" aria-label="{nilai}"></div><p><b>{ket}</b></p>'
    f'<div class="rel"><div style="width:{lebar:.0f}%"></div></div></div>'
    for i, (label, nilai, ket, lebar) in enumerate(kartu)) + '</div>', unsafe_allow_html=True)

t1, t2, t3, t4 = st.tabs(["Perkembangan", "Komoditas", "Wilayah", "Data"])
top = per_kom.head(n).index

with t1:
    k = f[f.komoditas.isin(top)].pivot_table(index="tahun", columns="komoditas",
                                             values="izin", aggfunc="sum")
    k = k.reindex(columns=top).cumsum().reset_index().melt("tahun", value_name="izin")
    balap = px.bar(k, x="izin", y="komoditas", color="komoditas", orientation="h", text="izin",
                   animation_frame="tahun", range_x=[0, k.izin.max() * 1.15], height=430,
                   category_orders={"komoditas": list(top)})
    balap.update_layout(showlegend=False, yaxis_title=None)
    if balap.layout.updatemenus:
        putar = balap.layout.updatemenus[0].buttons[0].args[1]
        putar["frame"]["duration"], putar["transition"]["duration"] = 900, 600
    bagian(f"Akumulasi izin: {per_kom.index[0]} unggul di akhir periode",
           "Tekan tombol ▶ untuk melihat jumlah izin bertambah dari tahun ke tahun.", balap)
    tren = f.groupby("tahun", as_index=False).izin.sum()
    puncak = tren.loc[tren.izin.idxmax()]
    bagian(f"Penerbitan izin tertinggi pada {int(puncak.tahun)}: {int(puncak.izin)} izin",
           "Total izin yang terbit setiap tahun.",
           px.area(tren.astype({"tahun": str}), x="tahun", y="izin", markers=True, text="izin")
           .update_traces(textposition="top center", line_color=TEMBAGA, fillcolor="rgba(232,163,23,.18)"))
    s = f.assign(grup=f.komoditas.where(f.komoditas.isin(top), "Lainnya"))
    s = s.groupby(["tahun", "grup"], as_index=False).izin.sum()
    bagian(f"{per_kom.index[0]} memimpin dengan {per_kom.iloc[0] / total:.0%} izin",
           f"{n} komoditas teratas, sisanya digabung sebagai Lainnya.",
           px.bar(s.astype({"tahun": str}), x="tahun", y="izin", color="grup",
                  category_orders={"grup": [*top, "Lainnya"]}))

with t2:
    bagian(f"Tiga komoditas teratas memegang {per_kom.head(3).sum() / total:.0%} izin",
           "Klik kotak komoditas untuk melihat rincian wilayahnya.",
           px.treemap(f[f.izin > 0], path=["komoditas", "wilayah"], values="izin",
                      color_discrete_sequence=PALET, height=500))
    p = f.pivot_table(index="wilayah", columns="komoditas", values="izin", aggfunc="sum")
    p = p.reindex(index=per_wil[per_wil > 0].index, columns=per_kom[per_kom > 0].index)
    bagian("Tiap wilayah punya komoditas andalan yang berbeda" if p.idxmax(axis=1).nunique() > 1
           else f"Komoditas andalan wilayah terpilih: {p.columns[0]}",
           "Warna makin gelap berarti izin makin banyak.",
           px.imshow(p, color_continuous_scale=SKALA, aspect="auto", height=600, text_auto=True))

with t3:
    m = f.groupby(["wilayah", "lat", "lon"], as_index=False).izin.sum()
    bagian(f"{per_wil.index[0]} menjadi pusat izin",
           "Ukuran dan warna titik menunjukkan jumlah izin. Lokasi titik adalah perkiraan.",
           px.scatter_map(m[m.izin > 0], lat="lat", lon="lon", size="izin", color="izin",
                          color_continuous_scale=[EMAS, TEMBAGA, "#2B2D42"], hover_name="wilayah",
                          hover_data={"lat": False, "lon": False}, zoom=7,
                          center=dict(lat=-6.9, lon=107.6), map_style="carto-positron", height=480))
    w = f.groupby(["tahun", "wilayah"], as_index=False).izin.sum()
    bagian(f"Median antarwilayah hanya {w.izin.median():g} izin per tahun",
           "Titik jauh di atas kotak adalah wilayah dengan penerbitan jauh lebih tinggi.",
           px.box(w.astype({"tahun": str}), x="tahun", y="izin", points="all",
                  hover_data=["wilayah"], color_discrete_sequence=[TEMBAGA]))

with t4:
    tabel = f[["tahun", "wilayah", "komoditas", "izin"]]
    st.dataframe(tabel, hide_index=True, width="stretch")
    st.download_button("Unduh data terfilter", tabel.to_csv(index=False), "izin_tambang.csv", "text/csv")

st.caption(f"Sumber: Open Data Jabar, {JUDUL}.")
