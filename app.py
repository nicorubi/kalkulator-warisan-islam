
from decimal import Decimal, InvalidOperation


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


# Contoh pengujian
hasil = validasi_data(
    400000000,
    "Tidak ada",
    False,
    False,
    0,
    0
)

print(hasil)
