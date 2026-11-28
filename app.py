import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Kas Kelas XI F2",
    page_icon="💰",
    layout="wide"
)

# JUDUL WEBSITE
st.title("💰 SISTEM PENGOLAHAN UANG KAS KELAS")
st.subheader("Rancangan Projek Akhir Informatika")
st.write("SMA Negeri 1 Bangkalan | Kelas XI F2")

# ANGGOTA KELOMPOK
with st.expander("👥 Anggota Kelompok"):
    st.write("1. Farhat Miqdad Efendi (10)")
    st.write("2. Lopika Zena Zahraa (17)")
    st.write("3. Rifqian Ilhamdi (29)")
    st.write("4. Siti Aisa Dhiyaul Haq (31)")

st.divider()

# DATA TRANSAKSI
if "transaksi" not in st.session_state:
    st.session_state.transaksi = []

# FUNGSI REKURSIF
def hitung_total(data, jenis, indeks=0):
    if indeks >= len(data):
        return 0

    if data[indeks]["jenis"] == jenis:
        jumlah = data[indeks]["jumlah"]
    else:
        jumlah = 0

    return jumlah + hitung_total(data, jenis, indeks + 1)

# FUNGSI PERHITUNGAN
def hitung_saldo(data):
    masuk = hitung_total(data, "Masuk")
    keluar = hitung_total(data, "Keluar")
    return masuk - keluar

def format_rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

# MENGHITUNG TOTAL
pemasukan = hitung_total(
    st.session_state.transaksi, "Masuk"
)
pengeluaran = hitung_total(
    st.session_state.transaksi, "Keluar"
)
saldo = hitung_saldo(st.session_state.transaksi)

# DASHBOARD
st.header("📊 Ringkasan Kas Kelas")

kolom1, kolom2, kolom3 = st.columns(3)

kolom1.metric(
    "Total Pemasukan", format_rupiah(pemasukan)
)
kolom2.metric(
    "Total Pengeluaran", format_rupiah(pengeluaran)
)
kolom3.metric(
    "Saldo Kas Terkini", format_rupiah(saldo)
)

st.divider()

# MENU PROGRAM
menu = st.selectbox(
    "Pilih Menu",
    [
        "Input Pemasukan",
        "Input Pengeluaran",
        "Riwayat Transaksi",
        "Total Pemasukan & Pengeluaran",
        "Saldo Kas Terkini"
    ]
)

# INPUT PEMASUKAN DAN PENGELUARAN
if menu in ["Input Pemasukan", "Input Pengeluaran"]:

    st.header("📝 " + menu)

    with st.form("form_transaksi"):
        tanggal = st.date_input(
            "Tanggal transaksi",
            value=date.today()
        )

        jumlah = st.number_input(
            "Jumlah uang (Rp)",
            min_value=0,
            step=1000
        )

        keterangan = st.text_input(
            "Keterangan transaksi"
        )

        simpan = st.form_submit_button(
            "Simpan Transaksi",
            use_container_width=True
        )

        if simpan:
            if jumlah <= 0:
                st.error("Jumlah uang harus lebih dari nol!")

            elif keterangan.strip() == "":
                st.error("Keterangan harus diisi!")

            elif menu == "Input Pengeluaran" and jumlah > saldo:
                st.error("Saldo kas tidak mencukupi!")

            else:
                if menu == "Input Pemasukan":
                    jenis = "Masuk"
                else:
                    jenis = "Keluar"

                data_baru = {
                    "tanggal": tanggal.strftime("%d-%m-%Y"),
                    "jenis": jenis,
                    "jumlah": int(jumlah),
                    "ket": keterangan
                }

                st.session_state.transaksi.append(data_baru)

                st.success("Transaksi berhasil dicatat!")
                st.rerun()

# RIWAYAT TRANSAKSI
elif menu == "Riwayat Transaksi":

    st.header("📋 Riwayat Transaksi")

    if not st.session_state.transaksi:
        st.info("Belum ada transaksi.")

    else:
        riwayat = []

        # PERULANGAN FOR
        for nomor, item in enumerate(
            reversed(st.session_state.transaksi), start=1
        ):
            if item["jenis"] == "Masuk":
                jenis_tampil = "Pemasukan"
            else:
                jenis_tampil = "Pengeluaran"

            riwayat.append({
                "No": nomor,
                "Tanggal": item["tanggal"],
                "Jenis": jenis_tampil,
                "Keterangan": item["ket"],
                "Jumlah": format_rupiah(item["jumlah"])
            })

        st.dataframe(
            riwayat,
            use_container_width=True,
            hide_index=True
        )

# REKAP KEUANGAN
elif menu == "Total Pemasukan & Pengeluaran":

    st.header("📈 Rekap Laporan Kas")

    st.write("Total Pemasukan:", format_rupiah(pemasukan))
    st.write("Total Pengeluaran:", format_rupiah(pengeluaran))

    st.divider()

    st.subheader("Saldo Akhir:", format_rupiah(saldo))

# SALDO TERKINI
elif menu == "Saldo Kas Terkini":

    st.header("💵 Saldo Kas Terkini")
    st.metric("Saldo Kelas", format_rupiah(saldo))

    if saldo > 0:
        st.success("Saldo kas masih tersedia.")

    elif saldo == 0:
        st.info("Saldo kas saat ini Rp 0.")

    else:
        st.warning("Saldo kas berada di bawah nol.")

st.divider()

# INFORMASI PROYEK
st.caption(
    "Sistem Pengolahan Uang Kas Kelas XI F2 "
    "| Projek Akhir Informatika"
)
