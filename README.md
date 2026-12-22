# Sistem Parkir Kendaraan (OOP)

Implementasi sistem manajemen parkir kendaraan dengan **Python 3 murni** (tanpa dependensi eksternal) yang dirancang untuk mendemonstrasikan **abstraction**, **encapsulation**, **inheritance** (termasuk *multi-level inheritance*), dan **polymorphism** secara bersih serta lintas-platform.

[![CI](https://github.com/AlamsyahRamadhan/sistem-parkir-oop/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/AlamsyahRamadhan/sistem-parkir-oop/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-4b5563?style=flat-square)

---

## Ringkasan Desain

Pendekatan utama pada proyek ini adalah memisahkan aturan tiap jenis kendaraan dari logika manajemen area parkir:

- **`Kendaraan(ABC)`** mendefinisikan antarmuka wajib (`jenis`, `tarif_per_jam`, `slot_dibutuhkan`, `hitung_biaya`) dan mengenkapsulasi identitas kendaraan melalui `@property` dengan validasi input.
- **`Motor`**, **`Mobil`**, dan **`Truk`** mewarisi `Kendaraan` dengan aturan slot dan tarif masing-masing.
- **`MobilListrik`** mewarisi `Mobil` (*multi-level inheritance*) dan menimpa `hitung_biaya()` menggunakan `super()` untuk menerapkan diskon kendaraan listrik sebesar 20%.
- **`AreaParkir`** hanya berinteraksi dengan tipe abstrak `Kendaraan`. Saat check-out, `tiket.kendaraan.hitung_biaya(durasi)` dipanggil langsung secara polymorphic tanpa percabangan `if/elif isinstance(...)`.

## Diagram Kelas

```mermaid
classDiagram
    class Kendaraan {
        <<abstract>>
        #_plat_nomor: str
        #_merk: str
        #_warna: str
        #_waktu_masuk: datetime
        +jenis()* str
        +tarif_per_jam()* int
        +slot_dibutuhkan()* int
        +hitung_biaya(durasi_jam)* int
        +info_singkat() str
    }

    class Motor {
        +TARIF_JAM_PERTAMA: int = 2000
        +TARIF_JAM_BERIKUTNYA: int = 1000
    }

    class Mobil {
        +TARIF_JAM_PERTAMA: int = 5000
        +TARIF_JAM_BERIKUTNYA: int = 3000
    }

    class MobilListrik {
        -_kapasitas_baterai_kwh: float
        +DISKON_RAMAH_LINGKUNGAN: float = 0.20
    }

    class Truk {
        -_jumlah_sumbu: int
        +TARIF_DASAR_PER_JAM: int = 10000
        +BIAYA_PER_SUMBU: int = 2500
    }

    class AreaParkir {
        -_nama_area: str
        -_total_slot: int
        +masuk(kendaraan) TiketParkir
        +keluar(plat_nomor, durasi_jam) TiketParkir
        +cetak_struk(tiket) str
        +total_pendapatan() int
    }

    Kendaraan <|-- Motor
    Kendaraan <|-- Mobil
    Mobil <|-- MobilListrik
    Kendaraan <|-- Truk
    AreaParkir o-- Kendaraan : mengelola
```

## Skema Tarif dan Kapasitas

| Kendaraan | Pewarisan | Slot | Aturan Tarif |
| :--- | :--- | :---: | :--- |
| Motor | `Motor(Kendaraan)` | 1 | Rp2.000 jam pertama, Rp1.000/jam berikutnya |
| Mobil | `Mobil(Kendaraan)` | 2 | Rp5.000 jam pertama, Rp3.000/jam berikutnya |
| Mobil Listrik | `MobilListrik(Mobil)` | 2 | Tarif `Mobil` dengan diskon 20% |
| Truk | `Truk(Kendaraan)` | 4 | Rp10.000/jam + Rp2.500/jam per sumbu tambahan |

Durasi parkir dibulatkan ke atas dengan tarif minimum 1 jam.

## Menjalankan Program

Prasyarat: **Python 3.10+** (tidak memerlukan `pip install`).

```bash
git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git
cd sistem-parkir-oop
```

| Platform | Perintah |
| :--- | :--- |
| Windows (PowerShell / CMD) | `python main.py` |
| Linux / macOS | `python3 main.py` |
| Android (Termux) | `pkg install git python && python main.py` |

Opsi tambahan:

```bash
python3 main.py --demo     # Menjalankan simulasi otomatis tanpa input interaktif
python3 -m unittest -v     # Menjalankan seluruh unit test
```

## Contoh Output (`--demo`)

```text
1) Cek Inheritance:
   - Motor          | isinstance(Kendaraan): True | isinstance(Mobil): False
   - Mobil          | isinstance(Kendaraan): True | isinstance(Mobil): True
   - Mobil Listrik  | isinstance(Kendaraan): True | isinstance(Mobil): True
   - Truk           | isinstance(Kendaraan): True | isinstance(Mobil): False

3) Simulasi Polymorphism (hitung biaya 3 jam tanpa if/elif):
   - Motor          (B 1234 XYZ) : Rp4.000
   - Mobil          (D 5678 ABC) : Rp11.000
   - Mobil Listrik  (B 9012 EV ) : Rp8.800
   - Truk           (F 3456 TRK) : Rp37.500

==============================================
  STRUK PARKIR - Gedung IT Center
==============================================
  Kode Tiket  : PKR-0003
  Jenis       : Mobil Listrik
  Plat Nomor  : B 9012 EV
  Merk/Warna  : Hyundai Ioniq 5 / Abu-abu
  Slot Pakai  : 2
  Durasi      : 3 jam
  Total Biaya : Rp8.800
==============================================
```

## Struktur Repositori

```text
.
├── .github/workflows/ci.yml   # Pengujian otomatis (Linux, Windows, macOS)
├── kendaraan.py               # Abstract base class Kendaraan dan subclass
├── sistem_parkir.py           # TiketParkir, AreaParkir, format struk
├── main.py                    # CLI interaktif dan mode --demo
├── test_parkir.py             # Unit test (stdlib unittest)
├── pyproject.toml             # Metadata proyek Python
└── LICENSE                    # Lisensi MIT
```

## Lisensi

Dirilis di bawah lisensi [MIT](LICENSE).
