import streamlit as st
import datetime

# ─────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────
st.set_page_config(
    page_title="Logistik Pro",
    page_icon="📦",
    layout="centered",
)

# ─────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

:root {
    --bg: #0d0f14;
    --surface: #161921;
    --border: #2a2d38;
    --accent: #f5a623;
    --accent2: #4ecdc4;
    --danger: #ff6b6b;
    --success: #6bcb77;
    --text: #e8eaf0;
    --muted: #6b7280;
}

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: var(--bg);
    color: var(--text);
}

.stApp {
    background-color: var(--bg);
}

/* Hide streamlit branding */
#MainMenu, footer, header {visibility: hidden;}

/* Title banner */
.banner {
    background: linear-gradient(135deg, #1a1d26 0%, #0d0f14 100%);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent);
    border-radius: 12px;
    padding: 28px 32px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.banner::before {
    content: "📦";
    position: absolute;
    right: 24px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 64px;
    opacity: 0.08;
}
.banner h1 {
    font-size: 2rem;
    font-weight: 800;
    margin: 0 0 4px 0;
    color: var(--accent);
    letter-spacing: -0.5px;
}
.banner p {
    color: var(--muted);
    margin: 0;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
}

/* Status pill */
.status-bar {
    display: flex;
    align-items: center;
    gap: 12px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 24px;
}
.status-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.72rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1px;
}
.status-value {
    font-weight: 800;
    font-size: 1rem;
    letter-spacing: 1px;
}
.dot {
    width: 10px; height: 10px;
    border-radius: 50%;
    flex-shrink: 0;
}

/* State colors */
.state-BELUM_BAYAR  { color: #f5a623; }
.state-DIPROSES     { color: #4ecdc4; }
.state-DIKIRIM      { color: #74b9ff; }
.state-SELESAI      { color: #6bcb77; }
.dot-BELUM_BAYAR    { background: #f5a623; box-shadow: 0 0 8px #f5a623; }
.dot-DIPROSES       { background: #4ecdc4; box-shadow: 0 0 8px #4ecdc4; }
.dot-DIKIRIM        { background: #74b9ff; box-shadow: 0 0 8px #74b9ff; }
.dot-SELESAI        { background: #6bcb77; box-shadow: 0 0 8px #6bcb77; }

/* Stepper */
.stepper {
    display: flex;
    align-items: center;
    margin-bottom: 28px;
    gap: 0;
}
.step {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
    position: relative;
}
.step-circle {
    width: 36px; height: 36px;
    border-radius: 50%;
    border: 2px solid var(--border);
    background: var(--surface);
    display: flex; align-items: center; justify-content: center;
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--muted);
    z-index: 1;
    transition: all 0.3s;
}
.step-circle.active {
    border-color: var(--accent);
    background: var(--accent);
    color: #000;
    box-shadow: 0 0 16px rgba(245,166,35,0.4);
}
.step-circle.done {
    border-color: var(--success);
    background: var(--success);
    color: #000;
}
.step-label {
    margin-top: 6px;
    font-size: 0.62rem;
    color: var(--muted);
    text-align: center;
    font-family: 'Space Mono', monospace;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    white-space: nowrap;
}
.step-label.active { color: var(--accent); font-weight: 700; }
.step-label.done   { color: var(--success); }
.step-line {
    height: 2px;
    flex: 1;
    background: var(--border);
    margin-top: -18px;
}
.step-line.done { background: var(--success); }

/* Cards */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
}
.card-title {
    font-size: 0.72rem;
    font-family: 'Space Mono', monospace;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

/* Result messages */
.msg {
    border-radius: 8px;
    padding: 12px 16px;
    font-family: 'Space Mono', monospace;
    font-size: 0.82rem;
    margin-top: 8px;
    line-height: 1.5;
}
.msg-success { background: rgba(107,203,119,0.12); border-left: 3px solid var(--success); color: var(--success); }
.msg-error   { background: rgba(255,107,107,0.12); border-left: 3px solid var(--danger); color: var(--danger); }
.msg-info    { background: rgba(78,205,196,0.12); border-left: 3px solid var(--accent2); color: var(--accent2); }
.msg-warn    { background: rgba(245,166,35,0.12); border-left: 3px solid var(--accent); color: var(--accent); }

/* Resi box */
.resi-box {
    background: #0a0c10;
    border: 1px dashed var(--border);
    border-radius: 12px;
    padding: 24px;
    font-family: 'Space Mono', monospace;
    font-size: 0.8rem;
    line-height: 1.9;
}
.resi-header {
    text-align: center;
    font-size: 1rem;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 2px;
    border-bottom: 1px dashed var(--border);
    padding-bottom: 12px;
    margin-bottom: 16px;
}
.resi-row { display: flex; justify-content: space-between; }
.resi-key { color: var(--muted); }
.resi-val { color: var(--text); font-weight: 700; }
.resi-timeline {
    border-top: 1px dashed var(--border);
    margin-top: 16px;
    padding-top: 16px;
}
.timeline-item {
    display: flex;
    gap: 10px;
    margin-bottom: 8px;
    font-size: 0.75rem;
    color: var(--muted);
}
.timeline-dot { color: var(--accent); flex-shrink: 0; }

/* Divider */
.divider { border: none; border-top: 1px solid var(--border); margin: 20px 0; }

/* Streamlit button overrides */
.stButton > button {
    background: var(--accent) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
    letter-spacing: 0.5px;
}
.stButton > button:hover {
    background: #ffb83d !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 16px rgba(245,166,35,0.3) !important;
}
.stTextInput > div > div > input,
.stNumberInput > div > div > input {
    background: var(--bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'Space Mono', monospace !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(245,166,35,0.2) !important;
}
label { color: var(--muted) !important; font-size: 0.78rem !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────
def get_waktu():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

if "state" not in st.session_state:
    st.session_state.state = "BELUM_BAYAR"
    st.session_state.berat_paket = 0.0
    st.session_state.id_resi = "INV-213-2026"
    st.session_state.riwayat = [f"[{get_waktu()}] Pesanan dibuat. Status: BELUM_BAYAR"]
    st.session_state.msg = None
    st.session_state.msg_type = None

# ─────────────────────────────────────────
# LOGIC
# ─────────────────────────────────────────
def cek_berat_paket(berat):
    try:
        berat_float = float(berat)
    except (ValueError, TypeError):
        return "Input Tidak Valid: Berat harus berupa angka.", "error"

    if berat_float < 1:
        return "Paket Ditolak: Berat di bawah batas minimum (1 kg).", "error"
    elif 1 <= berat_float <= 50:
        st.session_state.berat_paket = berat_float
        return f"Paket Diterima: Berat {berat_float} kg masuk dalam rentang pengiriman.", "success"
    else:
        return "Paket Ditolak: Berat melebihi batas maksimum (50 kg).", "error"

def update_status(aksi):
    state = st.session_state.state
    if state == "BELUM_BAYAR":
        if aksi == "BAYAR":
            st.session_state.state = "DIPROSES"
            st.session_state.riwayat.append(f"[{get_waktu()}] Pembayaran berhasil diverifikasi.")
            return "Pembayaran Berhasil! Status saat ini: DIPROSES", "success"
        return "Gagal: Lakukan pembayaran terlebih dahulu.", "error"
    elif state == "DIPROSES":
        if aksi == "KIRIM":
            st.session_state.state = "DIKIRIM"
            st.session_state.riwayat.append(f"[{get_waktu()}] Paket diserahkan ke kurir.")
            return "Barang Berangkat! Status saat ini: DIKIRIM", "success"
        return "Gagal: Paket sedang disiapkan, aksi harus berurutan.", "error"
    elif state == "DIKIRIM":
        if aksi == "TERIMA":
            st.session_state.state = "SELESAI"
            st.session_state.riwayat.append(f"[{get_waktu()}] Paket telah diterima pelanggan.")
            return "Barang Sampai! Status saat ini: SELESAI", "success"
        return "Gagal: Paket masih dalam perjalanan.", "warn"
    elif state == "SELESAI":
        return "Transaksi sudah ditutup. Tidak ada aksi lebih lanjut.", "info"
    return "Aksi tidak dikenali.", "error"

# ─────────────────────────────────────────
# HEADER BANNER
# ─────────────────────────────────────────
st.markdown("""
<div class="banner">
  <h1>LOGISTIK PRO</h1>
  <p>SISTEM MANAJEMEN PENGIRIMAN PAKET · v2.0</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# STATUS BAR
# ─────────────────────────────────────────
state = st.session_state.state
state_labels = {
    "BELUM_BAYAR": "Menunggu Pembayaran",
    "DIPROSES": "Sedang Diproses",
    "DIKIRIM": "Dalam Pengiriman",
    "SELESAI": "Transaksi Selesai",
}
st.markdown(f"""
<div class="status-bar">
  <div class="dot dot-{state}"></div>
  <span class="status-label">Status Pesanan</span>
  <span class="status-value state-{state}">{state_labels.get(state, state)}</span>
  <span style="margin-left:auto; font-family:'Space Mono',monospace; font-size:0.7rem; color:#6b7280;">
    No. Resi: {st.session_state.id_resi}
  </span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# STEPPER
# ─────────────────────────────────────────
steps_order = ["BELUM_BAYAR", "DIPROSES", "DIKIRIM", "SELESAI"]
steps_labels = ["Belum Bayar", "Diproses", "Dikirim", "Selesai"]
steps_icons = ["💳", "⚙️", "🚚", "✅"]
current_idx = steps_order.index(state)

html_steps = '<div class="stepper">'
for i, (label, icon) in enumerate(zip(steps_labels, steps_icons)):
    if i < current_idx:
        circle_cls, label_cls = "done", "done"
        icon_char = "✓"
    elif i == current_idx:
        circle_cls, label_cls = "active", "active"
        icon_char = icon
    else:
        circle_cls, label_cls = "", ""
        icon_char = icon

    if i > 0:
        line_cls = "done" if i <= current_idx else ""
        html_steps += f'<div class="step-line {line_cls}"></div>'

    html_steps += f"""
    <div class="step">
      <div class="step-circle {circle_cls}">{icon_char}</div>
      <div class="step-label {label_cls}">{label}</div>
    </div>"""

html_steps += '</div>'
st.markdown(html_steps, unsafe_allow_html=True)

# ─────────────────────────────────────────
# MAIN CONTENT — TABS
# ─────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📦 Berat Paket", "🔄 Update Status", "📄 Cetak Resi"])

# ── TAB 1: Cek Berat ──────────────────────
with tab1:
    st.markdown('<div class="card"><div class="card-title">Validasi Berat Paket (ECP Test)</div>', unsafe_allow_html=True)

    berat_input = st.text_input(
        "Masukkan berat paket (kg)",
        placeholder="Contoh: 5.5",
        key="berat_input"
    )
    st.caption("Rentang valid: **1 kg – 50 kg**")

    if st.button("✔ Validasi Berat", key="btn_berat"):
        msg, mtype = cek_berat_paket(berat_input)
        st.session_state.msg = msg
        st.session_state.msg_type = mtype

    if st.session_state.msg_type in (None,) or "btn_berat" not in str(st.session_state.get("_last_action", "")):
        pass

    # Always show last berat result if triggered
    if st.session_state.get("msg") and st.session_state.get("msg_type"):
        mtype = st.session_state.msg_type
        css_class = {"success": "msg-success", "error": "msg-error", "info": "msg-info", "warn": "msg-warn"}.get(mtype, "msg-info")
        icon = {"success": "✅", "error": "❌", "info": "ℹ️", "warn": "⚠️"}.get(mtype, "")
        st.markdown(f'<div class="msg {css_class}">{icon} {st.session_state.msg}</div>', unsafe_allow_html=True)

    if st.session_state.berat_paket > 0:
        st.markdown(f"""
        <div style="margin-top:14px; display:flex; gap:10px; align-items:center;">
            <span style="color:#6b7280; font-size:0.75rem; font-family:'Space Mono',monospace;">BERAT TERSIMPAN:</span>
            <span style="color:#f5a623; font-weight:800; font-size:1.2rem;">{st.session_state.berat_paket} kg</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 2: Update Status ──────────────────
with tab2:
    st.markdown('<div class="card"><div class="card-title">Alur Status Pengiriman</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        disabled_bayar = state != "BELUM_BAYAR"
        if st.button("💳 Bayar", key="btn_bayar", disabled=disabled_bayar):
            msg, mtype = update_status("BAYAR")
            st.session_state.msg = msg
            st.session_state.msg_type = mtype
            st.rerun()

    with col2:
        disabled_kirim = state != "DIPROSES"
        if st.button("🚚 Kirim", key="btn_kirim", disabled=disabled_kirim):
            msg, mtype = update_status("KIRIM")
            st.session_state.msg = msg
            st.session_state.msg_type = mtype
            st.rerun()

    with col3:
        disabled_terima = state != "DIKIRIM"
        if st.button("✅ Terima", key="btn_terima", disabled=disabled_terima):
            msg, mtype = update_status("TERIMA")
            st.session_state.msg = msg
            st.session_state.msg_type = mtype
            st.rerun()

    if st.session_state.get("msg"):
        mtype = st.session_state.msg_type
        css_class = {"success": "msg-success", "error": "msg-error", "info": "msg-info", "warn": "msg-warn"}.get(mtype, "msg-info")
        icon = {"success": "✅", "error": "❌", "info": "ℹ️", "warn": "⚠️"}.get(mtype, "")
        st.markdown(f'<div class="msg {css_class}">{icon} {st.session_state.msg}</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Timeline riwayat
    st.markdown('<div class="card"><div class="card-title">Riwayat Aktifitas</div>', unsafe_allow_html=True)
    for item in reversed(st.session_state.riwayat):
        st.markdown(f"""
        <div class="timeline-item">
            <span class="timeline-dot">▶</span>
            <span>{item}</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 3: Cetak Resi ─────────────────────
with tab3:
    state_display = {
        "BELUM_BAYAR": "⏳ Belum Bayar",
        "DIPROSES": "⚙️ Diproses",
        "DIKIRIM": "🚚 Dikirim",
        "SELESAI": "✅ Selesai",
    }.get(state, state)

    timeline_html = ""
    for item in st.session_state.riwayat:
        timeline_html += f'<div class="timeline-item"><span class="timeline-dot">◆</span><span>{item}</span></div>'

    st.markdown(f"""
    <div class="resi-box">
      <div class="resi-header">📄 RESI PENGIRIMAN — LOGISTIK PRO</div>
      <div class="resi-row"><span class="resi-key">No. Resi</span><span class="resi-val">{st.session_state.id_resi}</span></div>
      <div class="resi-row"><span class="resi-key">Berat Paket</span><span class="resi-val">{st.session_state.berat_paket} kg</span></div>
      <div class="resi-row"><span class="resi-key">Status Akhir</span><span class="resi-val">{state_display}</span></div>
      <div class="resi-row"><span class="resi-key">Dicetak Pada</span><span class="resi-val">{get_waktu()}</span></div>
      <div class="resi-timeline">
        <div style="color:#6b7280; font-size:0.7rem; text-transform:uppercase; letter-spacing:1px; margin-bottom:10px;">Riwayat Perjalanan</div>
        {timeline_html}
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Reset Pesanan Baru"):
        for key in ["state", "berat_paket", "id_resi", "riwayat", "msg", "msg_type"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
