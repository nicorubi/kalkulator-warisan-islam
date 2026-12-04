from decimal import Decimal, InvalidOperation
from fractions import Fraction
import gradio as gr

def validasi_data(
    harta,
    pasangan,
    ayah,
    ibu,
    anak_laki,
    anak_perempuan
):
    try:
        harta = Decimal(str(harta))

        if not harta.is_finite():
            return False, "Harta harus berupa angka yang valid."

        if harta <= 0:
            return False, "Harta warisan harus lebih dari nol."

        if pasangan not in ["Tidak ada", "Suami", "Istri"]:
            return False, "Pilihan pasangan tidak valid."

        if not isinstance(ayah, bool) or not isinstance(ibu, bool):
            return False, "Status ayah dan ibu harus berupa pilihan Ya/Tidak."

        anak_laki = Decimal(str(anak_laki))
        anak_perempuan = Decimal(str(anak_perempuan))

        if not anak_laki.is_finite() or not anak_perempuan.is_finite():
            return False, "Jumlah anak harus berupa angka yang valid."

        if anak_laki < 0 or anak_perempuan < 0:
            return False, "Jumlah anak tidak boleh negatif."

        if anak_laki != anak_laki.to_integral_value():
            return False, "Jumlah anak laki-laki harus bilangan bulat."

        if anak_perempuan != anak_perempuan.to_integral_value():
            return False, "Jumlah anak perempuan harus bilangan bulat."

        total_anak = anak_laki + anak_perempuan

        if not (
            ayah
            or ibu
            or pasangan != "Tidak ada"
            or total_anak > 0
        ):
            return False, "Masukkan minimal satu ahli waris."

        return True, "Data berhasil divalidasi."

    except (ValueError, TypeError, InvalidOperation):
        return False, "Periksa kembali data yang dimasukkan."


def hitung_bagian_pasangan(harta, pasangan, ada_keturunan):
    harta = Decimal(str(harta))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if pasangan not in ["Tidak ada", "Suami", "Istri"]:
        raise ValueError("Pilihan pasangan tidak valid.")

    if not isinstance(ada_keturunan, bool):
        raise ValueError("Status keturunan harus Ya/Tidak.")

    if pasangan == "Tidak ada":
        return "0", Decimal("0")

    if pasangan == "Suami":
        if ada_keturunan:
            pembilang, penyebut = 1, 4
        else:
            pembilang, penyebut = 1, 2
    else:
        if ada_keturunan:
            pembilang, penyebut = 1, 8
        else:
            pembilang, penyebut = 1, 4

    pecahan = f"{pembilang}/{penyebut}"
    nominal = harta * Decimal(pembilang) / Decimal(penyebut)

    return pecahan, nominal

def hitung_bagian_ibu(harta, ada_keturunan, jumlah_saudara):
    harta = Decimal(str(harta))
    jumlah_saudara = Decimal(str(jumlah_saudara))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if not jumlah_saudara.is_finite():
        raise ValueError("Jumlah saudara tidak valid.")

    if jumlah_saudara < 0:
        raise ValueError("Jumlah saudara tidak boleh negatif.")

    if jumlah_saudara != jumlah_saudara.to_integral_value():
        raise ValueError("Jumlah saudara harus bilangan bulat.")

    if harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if jumlah_saudara < 0:
        raise ValueError("Jumlah saudara tidak boleh negatif.")

    if ada_keturunan or jumlah_saudara >= 2:
        pembilang, penyebut = 1, 6
    else:
        pembilang, penyebut = 1, 3

    pecahan = f"{pembilang}/{penyebut}"
    nominal = harta * Decimal(pembilang) / Decimal(penyebut)

    return pecahan, nominal

def hitung_bagian_ayah(
    harta,
    jumlah_anak_laki,
    jumlah_anak_perempuan
):
    harta = Decimal(str(harta))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if jumlah_anak_laki < 0 or jumlah_anak_perempuan < 0:
        raise ValueError("Jumlah anak tidak boleh negatif.")

    if jumlah_anak_laki > 0:
        pecahan = "1/6"
        nominal = harta / Decimal(6)
        asabah = False

    elif jumlah_anak_perempuan > 0:
        pecahan = "1/6 + Asabah"
        nominal = harta / Decimal(6)
        asabah = True

    else:
        pecahan = "Asabah"
        nominal = Decimal("0")
        asabah = True

    return pecahan, nominal, asabah

def hitung_sisa_warisan(harta, total_bagian_pasti):
    harta = Decimal(str(harta))
    total_bagian_pasti = Decimal(str(total_bagian_pasti))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if not total_bagian_pasti.is_finite():
        raise ValueError("Total bagian pasti tidak valid.")

    if total_bagian_pasti < 0:
        raise ValueError("Total bagian pasti tidak boleh negatif.")

    if total_bagian_pasti > harta:
        raise ValueError("Total bagian pasti melebihi harta warisan.")

    sisa = harta - total_bagian_pasti

    return sisa

def hitung_nominal(harta, bagian):
    harta = Decimal(str(harta))
    bagian = Fraction(bagian)

    if not harta.is_finite() or harta < 0:
        raise ValueError("Harta warisan tidak valid.")

    if bagian < 0:
        raise ValueError("Bagian warisan tidak boleh negatif.")

    nominal = Fraction(harta) * bagian

    return (
        Decimal(nominal.numerator)
        / Decimal(nominal.denominator)
    )

def hitung_total_bagian_pasti(daftar_bagian):
    total = Fraction(0, 1)

    for bagian in daftar_bagian:
        total += Fraction(bagian)

    return total

def hitung_sisa_bagian(total_bagian_pasti):
    total_bagian_pasti = Fraction(total_bagian_pasti)

    if total_bagian_pasti < 0:
        raise ValueError("Total bagian tidak boleh negatif.")

    if total_bagian_pasti > 1:
        raise ValueError("Total bagian melebihi satu.")

    sisa = Fraction(1, 1) - total_bagian_pasti

    return sisa

def hitung_aul(daftar_bagian):
    bagian = [Fraction(x) for x in daftar_bagian]

    if not bagian:
        raise ValueError("Daftar bagian tidak boleh kosong.")

    if any(x <= 0 for x in bagian):
        raise ValueError("Bagian harus lebih dari nol.")

    total = sum(bagian, Fraction(0, 1))

    if total <= 1:
        raise ValueError("Kasus ini tidak memerlukan aul.")

    bagian_baru = [x / total for x in bagian]

    return bagian_baru

def hitung_radd(daftar_bagian):
    bagian = [Fraction(x) for x in daftar_bagian]

    if not bagian:
        raise ValueError("Daftar bagian tidak boleh kosong.")

    if any(x <= 0 for x in bagian):
        raise ValueError("Bagian harus lebih dari nol.")

    total = sum(bagian, Fraction(0, 1))

    if total >= 1:
        raise ValueError("Kasus ini tidak memerlukan radd.")

    bagian_baru = [x / total for x in bagian]

    return bagian_baru

def hitung_nominal_semua(harta, daftar_bagian):
    harta = Decimal(str(harta))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    hasil = []

    for bagian in daftar_bagian:
        bagian = Fraction(bagian)

        if bagian < 0:
            raise ValueError("Bagian tidak boleh negatif.")

        nominal = hitung_nominal(harta, bagian)
        hasil.append(nominal)

    return hasil

def validasi_total_pembagian(harta, daftar_nominal):
    harta = Decimal(str(harta))
    total = sum(
        (Decimal(str(nominal)) for nominal in daftar_nominal),
        Decimal("0")
    )

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan tidak valid.")

    if total != harta:
        return False, harta - total

    return True, Decimal("0")

def format_rupiah(nominal):
    nominal = Decimal(str(nominal))
    nominal = nominal.quantize(Decimal("1"))

    return "Rp" + f"{nominal:,.0f}".replace(",", ".")

def cek_keturunan(jumlah_anak_laki, jumlah_anak_perempuan):
    laki = Decimal(str(jumlah_anak_laki))
    perempuan = Decimal(str(jumlah_anak_perempuan))

    if laki < 0 or perempuan < 0:
        raise ValueError("Jumlah anak tidak boleh negatif.")

    return laki > 0 or perempuan > 0

def hitung_total_anak(jumlah_anak_laki, jumlah_anak_perempuan):
    laki = Decimal(str(jumlah_anak_laki))
    perempuan = Decimal(str(jumlah_anak_perempuan))

    if not laki.is_finite() or not perempuan.is_finite():
        raise ValueError("Jumlah anak tidak valid.")

    if laki < 0 or perempuan < 0:
        raise ValueError("Jumlah anak tidak boleh negatif.")

    if laki != laki.to_integral_value():
        raise ValueError("Jumlah anak laki-laki harus bilangan bulat.")

    if perempuan != perempuan.to_integral_value():
        raise ValueError("Jumlah anak perempuan harus bilangan bulat.")

    return int(laki + perempuan)

def cek_jumlah_saudara(jumlah_saudara):
    saudara = Decimal(str(jumlah_saudara))

    if not saudara.is_finite():
        raise ValueError("Jumlah saudara tidak valid.")

    if saudara < 0:
        raise ValueError("Jumlah saudara tidak boleh negatif.")

    if saudara != saudara.to_integral_value():
        raise ValueError("Jumlah saudara harus bilangan bulat.")

    return saudara >= 2

def cek_ada_ahli_waris(
    pasangan,
    ayah,
    ibu,
    jumlah_anak_laki,
    jumlah_anak_perempuan
):
    return (
        pasangan != "Tidak ada"
        or ayah
        or ibu
        or Decimal(str(jumlah_anak_laki)) > 0
        or Decimal(str(jumlah_anak_perempuan)) > 0
    )

def validasi_pasangan(pasangan):
    pilihan_valid = ["Suami", "Istri", "Tidak ada"]

    if pasangan not in pilihan_valid:
        raise ValueError(
            "Pasangan harus diisi Suami, Istri, atau Tidak ada."
        )

    return pasangan

def hitung_jumlah_ahli_waris(
    pasangan,
    ayah,
    ibu,
    jumlah_anak_laki,
    jumlah_anak_perempuan
):
    jumlah = 0

    if pasangan != "Tidak ada":
        jumlah += 1

    if ayah:
        jumlah += 1

    if ibu:
        jumlah += 1

    jumlah += int(jumlah_anak_laki)
    jumlah += int(jumlah_anak_perempuan)

    return jumlah

def cek_kakek_ayah_terhalang(ada_ayah):
    if not isinstance(ada_ayah, bool):
        raise ValueError("Status ayah harus True atau False.")

    return ada_ayah

def cek_nenek_terhalang(ada_ibu):
    if not isinstance(ada_ibu, bool):
        raise ValueError("Status ibu harus True atau False.")

    return ada_ibu

def cek_saudara_terhalang(
    ada_ayah,
    jumlah_anak_laki
):
    if not isinstance(ada_ayah, bool):
        raise ValueError("Status ayah harus True atau False.")

    anak_laki = Decimal(str(jumlah_anak_laki))

    if not anak_laki.is_finite() or anak_laki < 0:
        raise ValueError("Jumlah anak laki-laki tidak valid.")

    if anak_laki != anak_laki.to_integral_value():
        raise ValueError("Jumlah anak laki-laki harus bilangan bulat.")

    return ada_ayah or anak_laki > 0

def cek_cucu_laki_terhalang(jumlah_anak_laki):
    anak_laki = Decimal(str(jumlah_anak_laki))

    if not anak_laki.is_finite() or anak_laki < 0:
        raise ValueError("Jumlah anak laki-laki tidak valid.")

    if anak_laki != anak_laki.to_integral_value():
        raise ValueError("Jumlah anak laki-laki harus bilangan bulat.")

    return anak_laki > 0
def identifikasi_hijab(
    ada_ayah,
    ada_ibu,
    jumlah_anak_laki
):
    return {
        "kakek_dari_ayah": cek_kakek_ayah_terhalang(ada_ayah),
        "nenek": cek_nenek_terhalang(ada_ibu),
        "saudara": cek_saudara_terhalang(
            ada_ayah,
            jumlah_anak_laki
        ),
        "cucu_laki_laki": cek_cucu_laki_terhalang(
            jumlah_anak_laki
        )
    }

DAFTAR_RENCANA_AHLI_WARIS = [
    "Suami",
    "Istri",
    "Ayah",
    "Ibu",
    "Anak laki-laki",
    "Anak perempuan",
    "Kakek dari pihak ayah",
    "Nenek dari pihak ayah",
    "Nenek dari pihak ibu",
    "Cucu laki-laki dari anak laki-laki",
    "Cucu perempuan dari anak laki-laki",
    "Saudara kandung laki-laki",
    "Saudara kandung perempuan",
    "Saudara seayah laki-laki",
    "Saudara seayah perempuan",
    "Saudara seibu laki-laki",
    "Saudara seibu perempuan"
]

def validasi_jenis_ahli_waris(nama):
    if nama not in DAFTAR_RENCANA_AHLI_WARIS:
        raise ValueError(
            f"Jenis ahli waris '{nama}' belum tersedia dalam program."
        )

    return nama

def tampilkan_daftar_ahli_waris():
    return "\n".join(
        f"{nomor}. {nama}"
        for nomor, nama in enumerate(
            DAFTAR_RENCANA_AHLI_WARIS,
            start=1
        )
    )

def validasi_harta(harta):
    try:
        nominal = Decimal(str(harta))
    except Exception:
        raise ValueError("Harta harus berupa angka.")

    if not nominal.is_finite():
        raise ValueError("Harta harus berupa angka yang valid.")

    if nominal <= 0:
        raise ValueError("Harta harus lebih besar dari nol.")

    return nominal

def validasi_jumlah_saudara(jumlah_saudara):
    try:
        jumlah = Decimal(str(jumlah_saudara))
    except Exception:
        raise ValueError("Jumlah saudara harus berupa angka.")

    if not jumlah.is_finite():
        raise ValueError("Jumlah saudara tidak valid.")

    if jumlah < 0:
        raise ValueError("Jumlah saudara tidak boleh negatif.")

    if jumlah != jumlah.to_integral_value():
        raise ValueError("Jumlah saudara harus bilangan bulat.")

    return int(jumlah)

def validasi_jumlah_anak(jumlah_anak_laki, jumlah_anak_perempuan):
    try:
        laki = Decimal(str(jumlah_anak_laki))
        perempuan = Decimal(str(jumlah_anak_perempuan))
    except Exception:
        raise ValueError("Jumlah anak harus berupa angka.")

    if not laki.is_finite() or not perempuan.is_finite():
        raise ValueError("Jumlah anak tidak valid.")

    if laki < 0 or perempuan < 0:
        raise ValueError("Jumlah anak tidak boleh negatif.")

    if laki != laki.to_integral_value() or perempuan != perempuan.to_integral_value():
        raise ValueError("Jumlah anak harus bilangan bulat.")

    return int(laki), int(perempuan)

def validasi_data_ahli_waris(pasangan, ayah, ibu):
    if pasangan not in ["Suami", "Istri", "Tidak ada"]:
        raise ValueError("Pilihan pasangan tidak valid.")

    if not isinstance(ayah, bool):
        raise ValueError("Data ayah harus berupa True atau False.")

    if not isinstance(ibu, bool):
        raise ValueError("Data ibu harus berupa True atau False.")

    return pasangan, ayah, ibu

def validasi_jenis_kelamin_pewaris(jenis_kelamin):
    if jenis_kelamin not in ["Laki-laki", "Perempuan"]:
        raise ValueError("Jenis kelamin pewaris tidak valid.")

    return jenis_kelamin

def validasi_status_pernikahan(jenis_kelamin, pasangan):
    if jenis_kelamin == "Laki-laki":
        pilihan_valid = ["Istri", "Tidak ada"]

    elif jenis_kelamin == "Perempuan":
        pilihan_valid = ["Suami", "Tidak ada"]

    else:
        raise ValueError("Jenis kelamin pewaris tidak valid.")

    if pasangan not in pilihan_valid:
        raise ValueError("Pilihan pasangan tidak sesuai dengan jenis kelamin pewaris.")

    return pasangan

def validasi_jenis_kelamin_ahli_waris(nama, jenis_kelamin):
    kategori_laki = [
        "Suami",
        "Ayah",
        "Anak laki-laki",
        "Kakek dari pihak ayah",
        "Cucu laki-laki dari anak laki-laki",
        "Saudara kandung laki-laki",
        "Saudara seayah laki-laki",
        "Saudara seibu laki-laki"
    ]

    kategori_perempuan = [
        "Istri",
        "Ibu",
        "Anak perempuan",
        "Nenek dari pihak ayah",
        "Nenek dari pihak ibu",
        "Cucu perempuan dari anak laki-laki",
        "Saudara kandung perempuan",
        "Saudara seayah perempuan",
        "Saudara seibu perempuan"
    ]

    if jenis_kelamin not in ["Laki-laki", "Perempuan"]:
        raise ValueError("Jenis kelamin ahli waris tidak valid.")

    if nama in kategori_laki and jenis_kelamin != "Laki-laki":
        raise ValueError("Jenis kelamin tidak sesuai dengan kategori ahli waris.")

    if nama in kategori_perempuan and jenis_kelamin != "Perempuan":
        raise ValueError("Jenis kelamin tidak sesuai dengan kategori ahli waris.")

    if nama not in kategori_laki and nama not in kategori_perempuan:
        raise ValueError("Kategori ahli waris tidak dikenal.")

    return True

def validasi_jumlah_ahli_waris(jumlah):
    try:
        nilai = Decimal(str(jumlah))
    except Exception:
        raise ValueError("Jumlah ahli waris harus berupa angka.")

    if not nilai.is_finite():
        raise ValueError("Jumlah ahli waris tidak valid.")

    if nilai < 0:
        raise ValueError("Jumlah ahli waris tidak boleh negatif.")

    if nilai != nilai.to_integral_value():
        raise ValueError("Jumlah ahli waris harus bilangan bulat.")

    return int(nilai)

def hitung_bagian_anak(sisa, jumlah_anak_laki, jumlah_anak_perempuan):
    sisa = Decimal(str(sisa))
    laki = Decimal(str(jumlah_anak_laki))
    perempuan = Decimal(str(jumlah_anak_perempuan))

    if not sisa.is_finite() or sisa < 0:
        raise ValueError("Sisa warisan tidak valid.")

    if not laki.is_finite() or not perempuan.is_finite():
        raise ValueError("Jumlah anak tidak valid.")

    if laki < 0 or perempuan < 0:
        raise ValueError("Jumlah anak tidak boleh negatif.")

    if laki != laki.to_integral_value():
        raise ValueError("Jumlah anak laki-laki harus bilangan bulat.")

    if perempuan != perempuan.to_integral_value():
        raise ValueError("Jumlah anak perempuan harus bilangan bulat.")

    if laki + perempuan == 0:
        raise ValueError("Jumlah anak harus lebih dari nol.")

    if laki == 0:
        raise ValueError(
            "Kasus tanpa anak laki-laki menggunakan aturan bagian pasti anak perempuan."
        )

    total_bagian = (laki * 2) + perempuan
    nilai_satu_bagian = sisa / total_bagian

    bagian_per_anak_laki = nilai_satu_bagian * 2

    if perempuan > 0:
        bagian_per_anak_perempuan = nilai_satu_bagian
    else:
        bagian_per_anak_perempuan = Decimal("0")

    return bagian_per_anak_laki, bagian_per_anak_perempuan

def hitung_bagian_anak_perempuan(harta, jumlah_anak_perempuan):
    harta = Decimal(str(harta))
    jumlah_anak_perempuan = Decimal(str(jumlah_anak_perempuan))

    if not harta.is_finite() or harta <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    if not jumlah_anak_perempuan.is_finite():
        raise ValueError("Jumlah anak perempuan tidak valid.")

    if jumlah_anak_perempuan <= 0:
        raise ValueError("Jumlah anak perempuan harus lebih dari nol.")

    if jumlah_anak_perempuan != jumlah_anak_perempuan.to_integral_value():
        raise ValueError("Jumlah anak perempuan harus bilangan bulat.")

    if jumlah_anak_perempuan == 1:
        pembilang, penyebut = 1, 2
    else:
        pembilang, penyebut = 2, 3

    bagian_total = harta * Decimal(pembilang) / Decimal(penyebut)
    bagian_per_anak = bagian_total / jumlah_anak_perempuan

    return bagian_total, bagian_per_anak



def kalkulator_sederhana(
    harta,
    jenis_kelamin,
    pasangan,
    ayah,
    ibu,
    anak_laki,
    anak_perempuan
):
    from fractions import Fraction
    from decimal import Decimal

    try:
        nominal = validasi_harta(harta)
        laki, perempuan = validasi_jumlah_anak(
            anak_laki, anak_perempuan
        )

        validasi_status_pernikahan(jenis_kelamin, pasangan)

        if not isinstance(ayah, bool) or not isinstance(ibu, bool):
            raise ValueError("Status ayah dan ibu harus dipilih.")

        if pasangan == "Tidak ada":
            raise ValueError(
                "Versi ini masih memerlukan pasangan yang hidup."
            )

        if laki == 0:
            raise ValueError(
                "Versi ini sementara memerlukan minimal satu anak laki-laki."
            )

        # Bagian pasangan
        if pasangan == "Suami":
            bagian_pasangan = Fraction(1, 4)
        else:
            bagian_pasangan = Fraction(1, 8)

        nominal_pasangan = (
            nominal
            * Decimal(bagian_pasangan.numerator)
            / Decimal(bagian_pasangan.denominator)
        )

        # Bagian orang tua jika masih hidup
        bagian_orang_tua = Decimal("0")
        hasil = [
            f"Bagian {pasangan} (1/{bagian_pasangan.denominator}): "
            f"{format_rupiah(nominal_pasangan)}"
        ]

        if ayah:
            nominal_ayah = nominal / Decimal(6)
            bagian_orang_tua += nominal_ayah
            hasil.append(
                f"Bagian ayah (1/6): {format_rupiah(nominal_ayah)}"
            )

        if ibu:
            nominal_ibu = nominal / Decimal(6)
            bagian_orang_tua += nominal_ibu
            hasil.append(
                f"Bagian ibu (1/6): {format_rupiah(nominal_ibu)}"
            )

        # Sisa untuk anak-anak
        sisa = nominal - nominal_pasangan - bagian_orang_tua

        if sisa < 0:
            raise ValueError("Bagian ahli waris melebihi harta.")

        total_bobot = (2 * laki) + perempuan
        bagian_per_bobot = sisa / Decimal(total_bobot)

        hasil.append(
            f"Sisa untuk anak-anak: {format_rupiah(sisa)}"
        )

        hasil.append(
            f"Bagian setiap anak laki-laki: "
            f"{format_rupiah(bagian_per_bobot * 2)}"
        )

        if perempuan > 0:
            hasil.append(
                f"Bagian setiap anak perempuan: "
                f"{format_rupiah(bagian_per_bobot)}"
            )

        hasil.append(
            "Catatan: Simulasi terbatas untuk pasangan, "
            "ayah, ibu, dan keturunan dengan minimal satu anak laki-laki. "
            "Belum mencakup seluruh kondisi faraid, hijab, 'aul, "
            "radd, dan ahli waris lainnya."
        )

        return "\n".join(hasil)

    except (ValueError, ArithmeticError) as e:
        return f"Terjadi kesalahan: {e}"

demo = gr.Interface(
    fn=kalkulator_sederhana,
    inputs=[
        gr.Number(label="Harta warisan bersih (Rupiah)"),
        gr.Radio(
            ["Laki-laki", "Perempuan"],
            label="Jenis kelamin pewaris"
        ),
        gr.Radio(
            ["Suami", "Istri", "Tidak ada"],
            label="Pasangan yang masih hidup"
        ),
        gr.Checkbox(
            label="Ayah masih hidup",
            value=False
        ),
        gr.Checkbox(
            label="Ibu masih hidup",
            value=False
        ),
        gr.Number(label="Jumlah anak laki-laki", precision=0),
        gr.Number(label="Jumlah anak perempuan", precision=0)
    ],
    outputs=gr.Textbox(label="Hasil pembagian warisan", lines=8),
    title="Kalkulator Waris Islam (Faraid)",
    description=(
        "Aplikasi pembelajaran untuk simulasi pembagian warisan "
        "pada kasus pasangan dan anak."
    )
)

if __name__ == "__main__":
    demo.launch()
