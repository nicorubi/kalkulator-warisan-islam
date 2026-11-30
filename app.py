
import gradio as gr
from decimal import Decimal, InvalidOperation


def rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")


def hitung_waris(harta, pasangan, ayah, ibu, anak_laki, anak_perempuan):
    try:
        harta = Decimal(str(harta))
        anak_laki = int(anak_laki)
        anak_perempuan = int(anak_perempuan)

        if harta <= 0:
            return "Harta warisan harus lebih dari nol."

        if anak_laki < 0 or anak_perempuan < 0:
            return "Jumlah anak tidak boleh negatif."

        if anak_laki != float(anak_laki) or anak_perempuan != float(anak_perempuan):
            return "Jumlah anak harus bilangan bulat."

        if not (ayah or ibu or pasangan != "Tidak ada" or anak_laki or anak_perempuan):
            return "Masukkan minimal satu ahli waris."

        return (
            "Data berhasil diterima.\n"
            "Mesin perhitungan faraid akan kita lengkapi "
            "setelah aturan setiap kondisi diperiksa."
        )

    except (ValueError, TypeError, InvalidOperation):
        return "Periksa kembali data yang kamu masukkan."


with gr.Blocks(title="Kalkulator Waris Islam") as aplikasi:
    gr.Markdown("# Kalkulator Waris Islam (Faraid)")
    gr.Markdown(
        "Aplikasi pembelajaran untuk memahami pembagian "
        "harta warisan berdasarkan prinsip faraid."
    )

    harta = gr.Number(label="Harta warisan bersih (Rp)", precision=0)

    pasangan = gr.Radio(
        ["Tidak ada", "Suami", "Istri"],
        label="Pasangan yang ditinggalkan",
        value="Tidak ada"
    )

    ayah = gr.Checkbox(label="Ayah masih hidup")
    ibu = gr.Checkbox(label="Ibu masih hidup")

    anak_laki = gr.Number(
        label="Jumlah anak laki-laki",
        value=0,
        precision=0
    )

    anak_perempuan = gr.Number(
        label="Jumlah anak perempuan",
        value=0,
        precision=0
    )

    tombol = gr.Button("Hitung Warisan")
    hasil = gr.Textbox(label="Hasil", lines=5)

    tombol.click(
        fn=hitung_waris,
        inputs=[
            harta, pasangan, ayah, ibu,
            anak_laki, anak_perempuan
        ],
        outputs=hasil
    )

aplikasi.launch()
