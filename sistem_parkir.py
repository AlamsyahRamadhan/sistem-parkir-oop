"""Manajemen area parkir dan transaksi tiket berbasis polymorphism."""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime

from kendaraan import Kendaraan


def format_rupiah(nominal: int) -> str:
    return f"Rp{nominal:,.0f}".replace(",", ".")


@dataclass
class TiketParkir:
    kode_tiket: str
    kendaraan: Kendaraan
    slot_terpakai: int
    waktu_masuk: datetime
    waktu_keluar: datetime | None = None
    durasi_jam: int = 0
    total_biaya: int = 0


class AreaParkir:
    """Mengelola slot parkir, check-in, check-out, dan laporan pendapatan."""

    def __init__(self, nama_area: str, total_slot: int = 20) -> None:
        if total_slot <= 0:
            raise ValueError("Total slot parkir harus lebih dari 0.")
        self._nama_area = nama_area
        self._total_slot = total_slot
        self._slot_terpakai = 0
        self._nomor_urut = 0
        self._parkir_aktif: dict[str, TiketParkir] = {}
        self._riwayat: list[TiketParkir] = []

    @property
    def nama_area(self) -> str:
        return self._nama_area

    @property
    def total_slot(self) -> int:
        return self._total_slot

    @property
    def slot_terpakai(self) -> int:
        return self._slot_terpakai

    @property
    def slot_tersedia(self) -> int:
        return self._total_slot - self._slot_terpakai

    def masuk(self, kendaraan: Kendaraan) -> TiketParkir:
        plat = kendaraan.plat_nomor
        if plat in self._parkir_aktif:
            raise ValueError(f"Kendaraan dengan plat {plat} sudah berada di dalam area.")

        butuh_slot = kendaraan.slot_dibutuhkan()
        if butuh_slot > self.slot_tersedia:
            raise OverflowError(
                f"Slot tidak cukup untuk {kendaraan.jenis()} ({butuh_slot} slot dibutuhkan, "
                f"{self.slot_tersedia} slot tersedia)."
            )

        self._nomor_urut += 1
        kode = f"PKR-{self._nomor_urut:04d}"
        tiket = TiketParkir(
            kode_tiket=kode,
            kendaraan=kendaraan,
            slot_terpakai=butuh_slot,
            waktu_masuk=kendaraan.waktu_masuk,
        )
        self._parkir_aktif[plat] = tiket
        self._slot_terpakai += butuh_slot
        return tiket

    def keluar(self, plat_nomor: str, durasi_jam: int | None = None) -> TiketParkir:
        plat = plat_nomor.strip().upper()
        if plat not in self._parkir_aktif:
            raise KeyError(f"Kendaraan dengan plat {plat} tidak ditemukan di area parkir.")

        tiket = self._parkir_aktif.pop(plat)
        waktu_keluar = datetime.now()
        if durasi_jam is None:
            selisih_detik = max(0.0, (waktu_keluar - tiket.waktu_masuk).total_seconds())
            durasi = max(1, math.ceil(selisih_detik / 3600))
        else:
            durasi = max(1, int(durasi_jam))

        # Inti Polymorphism: memanggil hitung_biaya() tanpa if/elif cek tipe kendaraan.
        tiket.waktu_keluar = waktu_keluar
        tiket.durasi_jam = durasi
        tiket.total_biaya = tiket.kendaraan.hitung_biaya(durasi)

        self._slot_terpakai -= tiket.slot_terpakai
        self._riwayat.append(tiket)
        return tiket

    def daftar_kendaraan_aktif(self) -> list[TiketParkir]:
        return list(self._parkir_aktif.values())

    def riwayat_keluar(self) -> list[TiketParkir]:
        return list(self._riwayat)

    def total_pendapatan(self) -> int:
        return sum(t.total_biaya for t in self._riwayat)

    def status_ringkas(self) -> str:
        return (
            f"Area: {self._nama_area} | "
            f"Slot: {self._slot_terpakai}/{self._total_slot} terpakai "
            f"({self.slot_tersedia} tersedia) | "
            f"Kendaraan aktif: {len(self._parkir_aktif)} | "
            f"Pendapatan: {format_rupiah(self.total_pendapatan())}"
        )

    def cetak_struk(self, tiket: TiketParkir) -> str:
        k = tiket.kendaraan
        garis = "=" * 46
        baris = [
            garis,
            f"  STRUK PARKIR - {self._nama_area}",
            garis,
            f"  Kode Tiket  : {tiket.kode_tiket}",
            f"  Jenis       : {k.jenis()}",
            f"  Plat Nomor  : {k.plat_nomor}",
            f"  Merk/Warna  : {k.merk} / {k.warna}",
            f"  Slot Pakai  : {tiket.slot_terpakai}",
            f"  Masuk       : {tiket.waktu_masuk.strftime('%Y-%m-%d %H:%M:%S')}",
        ]
        if tiket.waktu_keluar is not None:
            baris.extend(
                [
                    f"  Keluar      : {tiket.waktu_keluar.strftime('%Y-%m-%d %H:%M:%S')}",
                    f"  Durasi      : {tiket.durasi_jam} jam",
                    f"  Total Biaya : {format_rupiah(tiket.total_biaya)}",
                ]
            )
        baris.append(garis)
        return "\n".join(baris)
