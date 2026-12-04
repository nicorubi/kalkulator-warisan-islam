from decimal import Decimal, InvalidOperation
from fractions import Fraction

DAFTAR_AHLI_WARIS = [
    "suami",
    "istri",
    "ayah",
    "ibu",
    "anak_laki_laki",
    "anak_perempuan",
    "kakek_dari_ayah",
    "nenek_dari_ayah",
    "nenek_dari_ibu",
    "cucu_laki_laki_dari_anak_laki_laki",
    "cucu_perempuan_dari_anak_laki_laki",
    "saudara_kandung_laki_laki",
    "saudara_kandung_perempuan",
    "saudara_seayah_laki_laki",
    "saudara_seayah_perempuan",
    "saudara_seibu_laki_laki",
    "saudara_seibu_perempuan",
]


def validasi_harta(harta):
    try:
        nominal = Decimal(str(harta))
    except (InvalidOperation, ValueError):
        raise ValueError("Harta warisan harus berupa angka.")

    if not nominal.is_finite() or nominal <= 0:
        raise ValueError("Harta warisan harus lebih dari nol.")

    return nominal


def validasi_ahli_waris(data):
    if not isinstance(data, dict):
        raise ValueError("Data ahli waris harus berbentuk dictionary.")

    for nama, jumlah in data.items():
        if nama not in DAFTAR_AHLI_WARIS:
            raise ValueError(f"Jenis ahli waris tidak dikenal: {nama}")

        try:
            angka = Decimal(str(jumlah))
        except (InvalidOperation, ValueError):
            raise ValueError(f"Jumlah {nama} harus berupa angka.")

        if (
            not angka.is_finite()
            or angka < 0
            or angka != angka.to_integral_value()
        ):
            raise ValueError(
                f"Jumlah {nama} harus bilangan bulat tidak negatif."
            )

    
    hasil_validasi = {
        nama: int(Decimal(str(jumlah)))
        for nama, jumlah in data.items()
    }

    # Suami dan istri tidak boleh tercatat bersamaan
    if hasil_validasi.get("suami", 0) > 0 and hasil_validasi.get("istri", 0) > 0:
        raise ValueError(
            "Suami dan istri tidak boleh menjadi pasangan pewaris yang sama."
        )

    # Jumlah pasangan maksimal satu
    if hasil_validasi.get("suami", 0) > 1 or hasil_validasi.get("istri", 0) > 1:
        raise ValueError("Jumlah pasangan maksimal satu.")

    # Setiap kategori orang tua dan kakek/nenek maksimal satu
    kategori_tunggal = [
        "ayah",
        "ibu",
        "kakek_dari_ayah",
        "nenek_dari_ayah",
        "nenek_dari_ibu",
    ]

    for nama in kategori_tunggal:
        if hasil_validasi.get(nama, 0) > 1:
            raise ValueError(
                f"Jumlah {nama} maksimal satu."
            )

    return hasil_validasi



def siapkan_perhitungan(harta, data_ahli_waris):
    nominal = validasi_harta(harta)
    ahli_waris = validasi_ahli_waris(data_ahli_waris)

    if not any(ahli_waris.values()):
        raise ValueError("Minimal harus ada satu ahli waris.")

    return {
        "harta": nominal,
        "ahli_waris": ahli_waris,
        "hasil": {},
        "catatan": [],
    }

def identifikasi_hijab_dasar(ahli_waris):
    data = validasi_ahli_waris(ahli_waris)

    terhalang = {}

    if data.get("ayah", 0) > 0:
        if data.get("kakek_dari_ayah", 0) > 0:
            terhalang["kakek_dari_ayah"] = (
                "Terhalang oleh ayah."
            )

    if data.get("ibu", 0) > 0:
        if data.get("nenek_dari_ayah", 0) > 0:
            terhalang["nenek_dari_ayah"] = (
                "Terhalang oleh ibu."
            )

        if data.get("nenek_dari_ibu", 0) > 0:
            terhalang["nenek_dari_ibu"] = (
                "Terhalang oleh ibu."
            )

    if data.get("anak_laki_laki", 0) > 0:
        if data.get("cucu_laki_laki_dari_anak_laki_laki", 0) > 0:
            terhalang["cucu_laki_laki_dari_anak_laki_laki"] = (
                "Terhalang oleh anak laki-laki."
            )

        if data.get("cucu_perempuan_dari_anak_laki_laki", 0) > 0:
            terhalang["cucu_perempuan_dari_anak_laki_laki"] = (
                "Terhalang oleh anak laki-laki."
            )

    return terhalang


def tentukan_bagian_pasangan(ahli_waris):
    data = validasi_ahli_waris(ahli_waris)

    ada_keturunan = any(
        data.get(nama, 0) > 0
        for nama in [
            "anak_laki_laki",
            "anak_perempuan",
            "cucu_laki_laki_dari_anak_laki_laki",
            "cucu_perempuan_dari_anak_laki_laki",
        ]
    )

    if data.get("suami", 0) == 1:
        return Fraction(1, 4) if ada_keturunan else Fraction(1, 2)

    if data.get("istri", 0) == 1:
        return Fraction(1, 8) if ada_keturunan else Fraction(1, 4)

    return Fraction(0, 1)

def tentukan_bagian_ibu(ahli_waris, jumlah_saudara=0):
    data = validasi_ahli_waris(ahli_waris)

    if data.get("ibu", 0) == 0:
        return Fraction(0, 1)

    if jumlah_saudara < 0 or int(jumlah_saudara) != jumlah_saudara:
        raise ValueError("Jumlah saudara harus bilangan bulat tidak negatif.")

    ada_keturunan = any(
        data.get(nama, 0) > 0
        for nama in [
            "anak_laki_laki",
            "anak_perempuan",
            "cucu_laki_laki_dari_anak_laki_laki",
            "cucu_perempuan_dari_anak_laki_laki",
        ]
    )

    if ada_keturunan or jumlah_saudara >= 2:
        return Fraction(1, 6)

    return Fraction(1, 3)

