<div align="center">

  <img src="./assets/banner.svg" width="100%" alt="Sistem Parkir Kendaraan OOP Banner" />

  <br />

  <a href="https://github.com/AlamsyahRamadhan/sistem-parkir-oop/actions/workflows/ci.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/AlamsyahRamadhan/sistem-parkir-oop/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=c0caf5&label=CI%203%20OS&color=9ece6a&labelColor=16161e" alt="Cross-Platform CI" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-1a1b26?style=for-the-badge&logo=python&logoColor=7dcfff&labelColor=16161e" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Dependencies-Zero-1a1b26?style=for-the-badge&logo=checkmarx&logoColor=9ece6a&labelColor=16161e" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/Paradigm-OOP-1a1b26?style=for-the-badge&logo=stackblitz&logoColor=bb9af7&labelColor=16161e" alt="OOP" />

  <p>
    Implementasi <strong>Object-Oriented Programming (OOP)</strong> untuk sistem parkir kendaraan menggunakan <strong>Python 3 murni</strong> — tanpa library eksternal, langsung jalan di Windows, Linux, macOS, Android (Termux), maupun Google Colab.
  </p>

</div>

---

## `~$ cat ~/architecture.svg`

<div align="center">
  <img src="./assets/architecture.svg" width="100%" alt="Diagram Hierarki OOP Kendaraan" />
</div>

<br />

## `~$ cat ~/tarif.md`

| Jenis Kendaraan | Pewarisan (Inheritance) | Slot | Skema Tarif |
| :--- | :--- | :---: | :--- |
| **Motor** | `Motor(Kendaraan)` | `1` | `Rp2.000` jam pertama + `Rp1.000`/jam berikutnya |
| **Mobil** | `Mobil(Kendaraan)` | `2` | `Rp5.000` jam pertama + `Rp3.000`/jam berikutnya |
| **Mobil Listrik** | `MobilListrik(Mobil)` | `2` | Tarif `Mobil` dengan **diskon -20%** insentif EV |
| **Truk** | `Truk(Kendaraan)` | `4` | `Rp10.000`/jam + `Rp2.500`/jam per sumbu tambahan |

## `~$ cat ~/oop-concepts.md`

- **Abstraction** — `Kendaraan(ABC)` menetapkan kontrak wajib: `jenis()`, `tarif_per_jam()`, `slot_dibutuhkan()`, `hitung_biaya()`.
- **Encapsulation** — Atribut `_plat_nomor`, `_merk`, `_warna`, `_waktu_masuk` diproteksi dan diakses melalui `@property` dengan validasi input.
- **Inheritance & Multi-level** — `Motor`, `Mobil`, `Truk` mewarisi `Kendaraan`; `MobilListrik` mewarisi `Mobil` dan memanfaatkan `super()`.
- **Polymorphism** — `AreaParkir.keluar()` memanggil `tiket.kendaraan.hitung_biaya(durasi)` **tanpa `if/elif` cek tipe kendaraan**.

## `~$ ./run.sh` — Cara Menjalankan di Semua Device

Tidak perlu `pip install`. Cukup **Python 3.10+**.

| Platform | Perintah |
| :--- | :--- |
| **Windows** (PowerShell/CMD) | `git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git && cd sistem-parkir-oop && python main.py` |
| **Linux / macOS** | `git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git && cd sistem-parkir-oop && python3 main.py` |
| **Android (Termux)** | `pkg update && pkg install git python && git clone https://github.com/AlamsyahRamadhan/sistem-parkir-oop.git && cd sistem-parkir-oop && python main.py` |

**Mode cepat tanpa input interaktif:**
```bash
python main.py --demo      # Simulasi otomatis Inheritance & Polymorphism
python -m unittest -v      # Jalankan 9 unit test (stdlib)
```

## `~$ python3 main.py --demo`

```text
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

## `~$ tree -L 2`

```text
sistem-parkir-oop/
├── assets/
│   ├── banner.svg           # Banner terminal Tokyo Night
│   └── architecture.svg     # Diagram visual hierarki OOP
├── .github/workflows/
│   └── ci.yml               # Test otomatis Linux, Windows, macOS
├── kendaraan.py             # Abstract class Kendaraan & subclass
├── sistem_parkir.py         # TiketParkir & AreaParkir
├── main.py                  # Menu CLI interaktif + flag --demo
└── test_parkir.py           # Unit test (stdlib unittest)
```

<br />

<div align="center">
  <sub>Dibuat dengan Python 3 stdlib · Tema Tokyo Night · <code>exit 0</code></sub>
</div>
