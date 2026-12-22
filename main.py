"""Entry point lintas-platform untuk Sistem Parkir OOP (Python stdlib saja)."""

from __future__ import annotations

import argparse

from kendaraan import Kendaraan, Mobil, MobilListrik, Motor, Truk
from sistem_parkir import AreaParkir, format_rupiah


def jalankan_demo() -> None:
    print("=== DEMO OOP SISTEM PARKIR (INHERITANCE & POLYMORPHISM) ===\n")
    area = AreaParkir("Gedung IT Center", total_slot=15)

    # Semua objek memiliki parent class yang sama (Kendaraan)
    armada: list[Kendaraan] = [
        Motor("B 1234 XYZ", "Honda Vario", "Hitam"),
        Mobil("D 5678 ABC", "Toyota Avanza", "Putih"),
        MobilListrik("B 9012 EV", "Hyundai Ioniq 5", "Abu-abu", kapasitas_baterai_kwh=72),
        Truk("F 3456 TRK", "Mitsubishi Canter", "Kuning", jumlah_sumbu=3),
    ]

    print("1) Cek Inheritance:")
    for k in armada:
        print(
            f"   - {k.jenis():<14} | isinstance(Kendaraan): {isinstance(k, Kendaraan)} "
            f"| isinstance(Mobil): {isinstance(k, Mobil)}"
        )

    print("\n2) Check-in Kendaraan:")
    for k in armada:
        tiket = area.masuk(k)
        print(f"   + {tiket.kode_tiket} -> {k}")
    print(f"   >> {area.status_ringkas()}")

    print("\n3) Simulasi Polymorphism (hitung biaya 3 jam tanpa if/elif):")
    durasi_simulasi = 3
    for k in armada:
        print(f"   - {k.jenis():<14} ({k.plat_nomor:<10}) : {format_rupiah(k.hitung_biaya(durasi_simulasi))}")

    print("\n4) Check-out & Struk:")
    tiket_keluar = area.keluar("B 9012 EV", durasi_jam=durasi_simulasi)
    print(area.cetak_struk(tiket_keluar))
    print(f"\n>> {area.status_ringkas()}")


def _input_int(prompt: str, minimum: int = 1) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            nilai = int(raw)
            if nilai < minimum:
                print(f"Nilai minimal adalah {minimum}.")
                continue
            return nilai
        except ValueError:
            print("Masukkan angka yang valid.")


def _input_float(prompt: str, minimum: float = 0.1) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            nilai = float(raw)
            if nilai < minimum:
                print(f"Nilai minimal adalah {minimum}.")
                continue
            return nilai
        except ValueError:
            print("Masukkan angka desimal yang valid.")


def buat_kendaraan_interaktif() -> Kendaraan:
    print("\nPilih jenis kendaraan:")
    print("  1. Motor")
    print("  2. Mobil")
    print("  3. Mobil Listrik (EV)")
    print("  4. Truk")
    pilihan = input("Pilihan (1-4): ").strip()

    plat = input("Plat nomor : ").strip()
    merk = input("Merk       : ").strip()
    warna = input("Warna      : ").strip()

    if pilihan == "1":
        return Motor(plat, merk, warna)
    if pilihan == "2":
        return Mobil(plat, merk, warna)
    if pilihan == "3":
        kwh = _input_float("Kapasitas baterai (kWh): ", minimum=1.0)
        return MobilListrik(plat, merk, warna, kapasitas_baterai_kwh=kwh)
    if pilihan == "4":
        sumbu = _input_int("Jumlah sumbu roda (min 2): ", minimum=2)
        return Truk(plat, merk, warna, jumlah_sumbu=sumbu)
    raise ValueError("Pilihan jenis kendaraan tidak valid.")


def jalankan_cli() -> None:
    area = AreaParkir("Area Parkir Utama", total_slot=20)
    while True:
        print("\n" + "=" * 46)
        print("  SISTEM PARKIR KENDARAAN (OOP PYTHON)")
        print("=" * 46)
        print(f"  {area.status_ringkas()}")
        print("-" * 46)
        print("  1. Kendaraan Masuk")
        print("  2. Kendaraan Keluar & Cetak Struk")
        print("  3. Daftar Kendaraan Terparkir")
        print("  4. Simulasi Demo Inheritance & Polymorphism")
        print("  5. Riwayat & Total Pendapatan")
        print("  0. Keluar")
        menu = input("Pilih menu: ").strip()

        try:
            if menu == "1":
                kendaraan = buat_kendaraan_interaktif()
                tiket = area.masuk(kendaraan)
                print(f"\nBerhasil masuk! Tiket: {tiket.kode_tiket}")
                print(f"  {kendaraan}")
            elif menu == "2":
                plat = input("Masukkan plat nomor kendaraan keluar: ").strip()
                durasi_raw = input("Durasi parkir (jam, kosongkan = otomatis): ").strip()
                durasi = int(durasi_raw) if durasi_raw else None
                tiket = area.keluar(plat, durasi_jam=durasi)
                print("\n" + area.cetak_struk(tiket))
            elif menu == "3":
                aktif = area.daftar_kendaraan_aktif()
                if not aktif:
                    print("\nArea parkir sedang kosong.")
                else:
                    print("\nKendaraan yang sedang terparkir:")
                    for idx, t in enumerate(aktif, start=1):
                        print(f"  {idx}. {t.kode_tiket} | {t.kendaraan}")
            elif menu == "4":
                print()
                jalankan_demo()
            elif menu == "5":
                riwayat = area.riwayat_keluar()
                print(f"\nTotal transaksi selesai: {len(riwayat)}")
                for t in riwayat:
                    print(
                        f"  - {t.kode_tiket} | {t.kendaraan.jenis():<14} "
                        f"| {t.kendaraan.plat_nomor:<10} | {t.durasi_jam} jam "
                        f"| {format_rupiah(t.total_biaya)}"
                    )
                print(f"Total Pendapatan: {format_rupiah(area.total_pendapatan())}")
            elif menu == "0":
                print("Terima kasih. Program selesai.")
                break
            else:
                print("Menu tidak tersedia.")
        except (ValueError, KeyError, OverflowError) as exc:
            print(f"\n[ERROR] {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sistem Parkir Kendaraan OOP (Inheritance & Polymorphism)."
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Jalankan demo otomatis tanpa menu interaktif.",
    )
    args = parser.parse_args()

    if args.demo:
        jalankan_demo()
    else:
        jalankan_cli()


if __name__ == "__main__":
    main()
