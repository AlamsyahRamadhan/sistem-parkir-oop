# Sistem Parkir Kendaraan (OOP Python)

Implementasi **Object-Oriented Programming (OOP)** untuk sistem manajemen parkir kendaraan menggunakan **Python 3 murni (tanpa library eksternal / zero dependency)**, sehingga dapat langsung dijalankan di Windows, Linux, macOS, Android (Termux / Pydroid 3), iOS (Pythonista / a-Shell), maupun Google Colab.

![Cross-Platform Test](https://github.com/AlamsyahRamadhan/sistem-parkir-oop/actions/workflows/ci.yml/badge.svg)

## Konsep OOP yang Diterapkan

| Konsep | Implementasi |
| :--- | :--- |
| **Abstraction** | `Kendaraan(ABC)` dengan abstract method `jenis()`, `tarif_per_jam()`, `slot_dibutuhkan()`, dan `hitung_biaya(durasi_jam)`. |
| **Encapsulation** | Atribut kendaraan (`_plat_nomor`, `_merk`, `_warna`, `_waktu_masuk`) dilindungi dan diakses lewat `@property`. |
| **Inheritance** | `Motor`, `Mobil`, dan `Truk` mewarisi `Kendaraan`. |
| **Multi-level Inheritance** | `MobilListrik` mewarisi `Mobil` (yang mewarisi `Kendaraan`). |
| **Polymorphism** | `AreaParkir.keluar()` memanggil `tiket.kendaraan.hitung_biaya(durasi)` tanpa `if/elif` pengecekan tipe kendaraan. |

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
        +TARIF_JAM_PERTAMA = 2000
        +TARIF_JAM_BERIKUTNYA = 1000
        +hitung_biaya(durasi_jam) int
    }

    class Mobil {
        +TARIF_JAM_PERTAMA = 5000
        +TARIF_JAM_BERIKUTNYA = 3000
        +hitung_biaya(durasi_jam) int
    }

    class MobilListrik {
        -_kapasitas_baterai_kwh: float
        +DISKON_RAMAH_LINGKUNGAN = 0.20
        +hitung_biaya(durasi_jam) int
    }

    class Truk {
        -_jumlah_sumbu: int
        +TARIF_DASAR_PER_JAM = 10000
        +BIAYA_PER_SUMBU = 2500
        +hitung_biaya(durasi_jam) int
    }

    Kendaraan <|-- Motor
    Kendaraan <|-- Mobil
    Mobil <|-- MobilListrik
    Kendaraan <|-- Truk
```

## Struktur Proyek

```text
sistem-parkir-oop/
├── kendaraan.py     # Abstract class Kendaraan + subclass Motor, Mobil, MobilListrik, Truk
├── sistem_parkir.py # Kelas TiketParkir & AreaParkir (check-in, check-out, struk, pendapatan)
├── main.py          # Menu CLI interaktif + mode --demo otomatis
├── test_parkir.py   # Unit test (stdlib unittest)
└── .github/workflows/ci.yml # Pengujian otomatis di Linux, Windows, dan macOS
```

## Cara Menjalankan di Semua Device

Pastikan Python **3.10+** sudah terpasang. Tidak perlu `pip install`.

### Windows (PowerShell / CMD)
```powershell
git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git
cd sistem-parkir-oop
python main.py
```

### Linux / macOS
```bash
git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git
cd sistem-parkir-oop
python3 main.py
```

### Android (Termux)
```bash
pkg update && pkg install git python
git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git
cd sistem-parkir-oop
python main.py
```

### Mode Demo Otomatis (Tanpa Input Manual)
```bash
python main.py --demo
```

### Menjalankan Unit Test
```bash
python -m unittest -v
```
