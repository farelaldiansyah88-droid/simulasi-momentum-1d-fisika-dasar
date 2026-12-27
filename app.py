import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import time

st.set_page_config(
    page_title="Simulasi Tumbukan 1D",
    layout="wide",
    initial_sidebar_state="expanded",
)


def klasifikasi_tumbukan(e):
    if np.isclose(e, 1.0, atol=1e-9):
        return "Lenting Sempurna"
    if np.isclose(e, 0.0, atol=1e-9):
        return "Tidak Lenting Sama Sekali"
    return "Lenting Sebagian"


def hitung_fisika_tumbukan(m1, v1, m2, v2, e):
    v1_akhir = (m1 * v1 + m2 * v2 - m2 * e * (v1 - v2)) / (m1 + m2)
    v2_akhir = (m1 * v1 + m2 * v2 + m1 * e * (v1 - v2)) / (m1 + m2)

    p1_awal = m1 * v1
    p2_awal = m2 * v2
    p_awal = p1_awal + p2_awal

    p1_akhir = m1 * v1_akhir
    p2_akhir = m2 * v2_akhir
    p_akhir = p1_akhir + p2_akhir

    impuls_1 = p1_akhir - p1_awal
    impuls_2 = p2_akhir - p2_awal

    ek_awal = 0.5 * m1 * (v1 ** 2) + 0.5 * m2 * (v2 ** 2)
    ek_akhir = 0.5 * m1 * (v1_akhir ** 2) + 0.5 * m2 * (v2_akhir ** 2)
    ek_hilang = ek_awal - ek_akhir
    persen_hilang = (ek_hilang / ek_awal * 100.0) if ek_awal > 0.0 else 0.0

    return {
        "v1_akhir": v1_akhir,
        "v2_akhir": v2_akhir,
        "p1_awal": p1_awal,
        "p2_awal": p2_awal,
        "p_awal": p_awal,
        "p1_akhir": p1_akhir,
        "p2_akhir": p2_akhir,
        "p_akhir": p_akhir,
        "impuls_1": impuls_1,
        "impuls_2": impuls_2,
        "ek_awal": ek_awal,
        "ek_akhir": ek_akhir,
        "ek_hilang": ek_hilang,
        "persen_hilang": persen_hilang,
        "jenis": klasifikasi_tumbukan(e),
        "akan_bertumbukan_awal": v1 > v2,
    }


def hitung_jari_jari(m1, m2):
    r_min, r_max = 0.38, 0.95
    m_ref = max(m1, m2, 1.0)
    r1 = np.clip(0.55 * (m1 / m_ref) ** (1 / 3) + 0.25, r_min, r_max)
    r2 = np.clip(0.55 * (m2 / m_ref) ** (1 / 3) + 0.25, r_min, r_max)
    return float(r1), float(r2)


class SimulasiTumbukan1D:
    def __init__(self, m1, v1, m2, v2, e):
        self.m1 = m1
        self.m2 = m2
        self.v1 = v1
        self.v2 = v2
        self.e = e

        self.r1, self.r2 = hitung_jari_jari(m1, m2)
        v_maks = max(abs(v1), abs(v2), 1.0)
        self.half_track = max(10.0, min(30.0, 2.5 * v_maks))
        self.x_min = -self.half_track
        self.x_max = self.half_track

        offset = max(self.r1 + self.r2 + 2.5, self.half_track * 0.45)
        self.x1 = -min(offset, self.half_track - self.r1 - 0.5)
        self.x2 = min(offset, self.half_track - self.r2 - 0.5)

        self.t = 0.0
        self.dt = 1.0 / 30.0
        self.flash_timer = 0.0
        self.jumlah_tumbukan = 0

    def langkah(self):
        sisa_dt = self.dt
        sub_iter = 0
        while sisa_dt > 1e-9 and sub_iter < 8:
            sub_iter += 1
            t_events = []

            v_rel = self.v1 - self.v2
            jarak_celah = (self.x2 - self.x1) - (self.r1 + self.r2)
            if v_rel > 1e-9 and jarak_celah >= -1e-9:
                t_col = max(0.0, jarak_celah / v_rel)
                if t_col <= sisa_dt:
                    t_events.append((t_col, "benda"))

            if self.v1 < -1e-9:
                t_w1 = (self.x_min + self.r1 - self.x1) / self.v1
                if 0.0 <= t_w1 <= sisa_dt:
                    t_events.append((t_w1, "dinding_kiri"))

            if self.v2 > 1e-9:
                t_w2 = (self.x_max - self.r2 - self.x2) / self.v2
                if 0.0 <= t_w2 <= sisa_dt:
                    t_events.append((t_w2, "dinding_kanan"))

            if not t_events:
                self.x1 += self.v1 * sisa_dt
                self.x2 += self.v2 * sisa_dt
                sisa_dt = 0.0
            else:
                t_events.sort(key=lambda item: item[0])
                t_ev, jenis_ev = t_events[0]

                self.x1 += self.v1 * t_ev
                self.x2 += self.v2 * t_ev
                sisa_dt -= t_ev

                if jenis_ev == "benda":
                    v1_baru = (
                        self.m1 * self.v1 + self.m2 * self.v2 - self.m2 * self.e * (self.v1 - self.v2)
                    ) / (self.m1 + self.m2)
                    v2_baru = (
                        self.m1 * self.v1 + self.m2 * self.v2 + self.m1 * self.e * (self.v1 - self.v2)
                    ) / (self.m1 + self.m2)
                    self.v1 = v1_baru
                    self.v2 = v2_baru
                    self.flash_timer = 0.65
                    self.jumlah_tumbukan += 1
                    tengah = 0.5 * (self.x1 + self.x2)
                    self.x1 = tengah - 0.5 * (self.r1 + self.r2)
                    self.x2 = tengah + 0.5 * (self.r1 + self.r2)
                elif jenis_ev == "dinding_kiri":
                    self.x1 = self.x_min + self.r1
                    self.v1 = abs(self.v1)
                elif jenis_ev == "dinding_kanan":
                    self.x2 = self.x_max - self.r2
                    self.v2 = -abs(self.v2)

        self.t += self.dt
        if self.flash_timer > 0.0:
            self.flash_timer = max(0.0, self.flash_timer - self.dt)


def gambar_frame(sim, v1_awal, v2_awal, e):
    fig, ax = plt.subplots(figsize=(11, 4.5))
    fig.patch.set_facecolor("#0f172a")
    ax.set_facecolor("#1e293b")

    pad_x = sim.half_track * 0.06
    ax.set_xlim(sim.x_min - pad_x, sim.x_max + pad_x)
    ax.set_ylim(-1.9, 4.2)
    ax.set_aspect("equal")

    ax.axhline(0.0, color="#64748b", linewidth=2.0, zorder=1)
    ax.plot([sim.x_min, sim.x_min], [-1.2, 2.5], color="#eab308", linewidth=4.5, zorder=2)
    ax.plot([sim.x_max, sim.x_max], [-1.2, 2.5], color="#eab308", linewidth=4.5, zorder=2)

    for wall_x, sign in [(sim.x_min, -1), (sim.x_max, 1)]:
        for hy in np.linspace(-1.1, 2.3, 8):
            ax.plot([wall_x, wall_x + sign * 0.35], [hy, hy + 0.25], color="#ca8a04", linewidth=1.2)

    step_tick = 2.0 if sim.half_track <= 14.0 else 5.0
    ticks = np.arange(np.ceil(sim.x_min / step_tick) * step_tick, sim.x_max + 0.01, step_tick)
    ax.set_xticks(ticks)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors="#cbd5e1", labelsize=9)
    ax.set_xlabel("Posisi pada Lintasan (meter)", color="#cbd5e1", fontsize=10, labelpad=8)
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#475569")

    benda_a = patches.Circle((sim.x1, sim.r1), sim.r1, facecolor="#2563eb", edgecolor="#93c5fd", linewidth=2, zorder=4)
    benda_b = patches.Circle((sim.x2, sim.r2), sim.r2, facecolor="#dc2626", edgecolor="#fca5a5", linewidth=2, zorder=4)
    ax.add_patch(benda_a)
    ax.add_patch(benda_b)

    ax.text(sim.x1, sim.r1, f"A\n{sim.m1:.1f}kg", color="white", ha="center", va="center", fontsize=8, fontweight="bold", zorder=5)
    ax.text(sim.x2, sim.r2, f"B\n{sim.m2:.1f}kg", color="white", ha="center", va="center", fontsize=8, fontweight="bold", zorder=5)

    skala_panah = max(1.0, max(abs(v1_awal), abs(v2_awal)) / 3.2)

    def gambar_panah(x, y_dasar, v, warna):
        if abs(v) >= 1e-3:
            panjang = np.sign(v) * min(3.8, max(0.55, abs(v) / skala_panah))
            panah = patches.FancyArrowPatch(
                (x, y_dasar),
                (x + panjang, y_dasar),
                mutation_scale=14,
                color=warna,
                linewidth=2.4,
                zorder=6,
            )
            ax.add_patch(panah)

    gambar_panah(sim.x1, 2 * sim.r1 + 0.35, sim.v1, "#60a5fa")
    gambar_panah(sim.x2, 2 * sim.r2 + 0.35, sim.v2, "#f87171")

    p_total = sim.m1 * sim.v1 + sim.m2 * sim.v2
    ax.text(
        0.02,
        0.95,
        f"Waktu (t)   : {sim.t:6.2f} s\n"
        f"v1 (Benda A): {sim.v1:+7.2f} m/s\n"
        f"v2 (Benda B): {sim.v2:+7.2f} m/s\n"
        f"p Total     : {p_total:+7.2f} kg.m/s",
        transform=ax.transAxes,
        color="#f8fafc",
        fontsize=9.5,
        va="top",
        family="monospace",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#0f172a", edgecolor="#334155", alpha=0.88),
        zorder=7,
    )

    if sim.flash_timer > 0.0:
        alpha = min(1.0, sim.flash_timer / 0.65)
        ax.text(
            0.5,
            0.82,
            "TUMBUKAN!",
            transform=ax.transAxes,
            color="#fde047",
            fontsize=18,
            fontweight="bold",
            ha="center",
            va="center",
            alpha=alpha,
            zorder=8,
        )
        x_kontak = (sim.x1 * sim.r2 + sim.x2 * sim.r1) / (sim.r1 + sim.r2)
        kilatan = patches.Circle(
            (x_kontak, 0.5 * (sim.r1 + sim.r2)),
            (sim.r1 + sim.r2) * 0.9,
            facecolor="#fef08a",
            edgecolor="none",
            alpha=0.55 * alpha,
            zorder=3,
        )
        ax.add_patch(kilatan)

    ax.set_title(
        f"Simulasi Tumbukan 1D Tanpa Gesekan  |  {klasifikasi_tumbukan(e)} (e = {e:.2f})",
        color="#f1f5f9",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    plt.tight_layout()
    return fig


st.title("Simulasi Hukum Kekekalan Momentum Linier (Tumbukan 1D)")

with st.sidebar:
    st.header("Parameter Fisik Sistem")
    m1 = st.number_input("Massa Benda A (m1, kg)", min_value=0.1, value=2.0, step=0.5)
    v1 = st.number_input("Kecepatan Awal Benda A (v1, m/s)", value=5.0, step=1.0)
    m2 = st.number_input("Massa Benda B (m2, kg)", min_value=0.1, value=4.0, step=0.5)
    v2 = st.number_input("Kecepatan Awal Benda B (v2, m/s)", value=-3.0, step=1.0)
    e = st.slider("Koefisien Restitusi (e)", min_value=0.0, max_value=1.0, value=1.0, step=0.05)
    durasi = st.slider("Durasi Animasi (detik)", min_value=3, max_value=15, value=8)
    mulai = st.button("Jalankan Simulasi", type="primary", use_container_width=True)

hasil = hitung_fisika_tumbukan(m1, v1, m2, v2, e)

plot_placeholder = st.empty()
sim_awal = SimulasiTumbukan1D(m1, v1, m2, v2, e)
fig_awal = gambar_frame(sim_awal, v1, v2, e)
plot_placeholder.pyplot(fig_awal)
plt.close(fig_awal)

if mulai:
    sim = SimulasiTumbukan1D(m1, v1, m2, v2, e)
    jumlah_frame = int(durasi / sim.dt)
    for _ in range(jumlah_frame):
        sim.langkah()
        fig = gambar_frame(sim, v1, v2, e)
        plot_placeholder.pyplot(fig)
        plt.close(fig)
        time.sleep(0.015)

st.subheader("Laporan Analitis Tumbukan 1D")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Jenis Tumbukan", hasil["jenis"], f"e = {e:.3f}")
col2.metric("Energi Kinetik Awal", f"{hasil['ek_awal']:.4f} J")
col3.metric("Energi Kinetik Akhir", f"{hasil['ek_akhir']:.4f} J")
col4.metric("Energi Kinetik Hilang", f"{hasil['ek_hilang']:.4f} J", f"{hasil['persen_hilang']:.2f}%")

status_awal = (
    "Kedua benda bergerak saling mendekat (tumbukan langsung akan terjadi)."
    if hasil["akan_bertumbukan_awal"]
    else "Benda tidak saling mendekat sejak awal (v1 <= v2); tumbukan terjadi setelah pantulan dinding elastis."
)
st.info(status_awal)

st.table({
    "Besaran": [
        "Massa (kg)",
        "Kecepatan Awal (m/s)",
        "Kecepatan Akhir (m/s)",
        "Momentum Awal (kg.m/s)",
        "Momentum Akhir (kg.m/s)",
        "Impuls / Delta p (N.s)",
    ],
    "Benda A": [
        f"{m1:.3f}",
        f"{v1:.3f}",
        f"{hasil['v1_akhir']:.3f}",
        f"{hasil['p1_awal']:.3f}",
        f"{hasil['p1_akhir']:.3f}",
        f"{hasil['impuls_1']:.3f}",
    ],
    "Benda B": [
        f"{m2:.3f}",
        f"{v2:.3f}",
        f"{hasil['v2_akhir']:.3f}",
        f"{hasil['p2_awal']:.3f}",
        f"{hasil['p2_akhir']:.3f}",
        f"{hasil['impuls_2']:.3f}",
    ],
    "Total": [
        f"{m1 + m2:.3f}",
        "-",
        "-",
        f"{hasil['p_awal']:.3f}",
        f"{hasil['p_akhir']:.3f}",
        f"{hasil['impuls_1'] + hasil['impuls_2']:.3f}",
    ],
})

st.caption(f"Selisih Momentum Total (|p_akhir - p_awal|): {abs(hasil['p_akhir'] - hasil['p_awal']):.6e} kg.m/s")
