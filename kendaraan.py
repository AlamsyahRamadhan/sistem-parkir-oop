"""Hierarki kelas kendaraan dengan Inheritance, Encapsulation, dan Polymorphism."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime


class Kendaraan(ABC):
    """Abstract base class untuk semua jenis kendaraan di area parkir."""

    def __init__(self, plat_nomor: str, merk: str, warna: str) -> None:
        plat = plat_nomor.strip().upper()
        if not plat:
            raise ValueError("Plat nomor tidak boleh kosong.")
        self._plat_nomor: str = plat
        self._merk: str = merk.strip() or "Tidak diketahui"
        self._warna: str = warna.strip() or "Tidak diketahui"
        self._waktu_masuk: datetime = datetime.now()

    @property
    def plat_nomor(self) -> str:
        return self._plat_nomor

    @property
    def merk(self) -> str:
        return self._merk

    @property
    def warna(self) -> str:
        return self._warna

    @property
    def waktu_masuk(self) -> datetime:
        return self._waktu_masuk

    @abstractmethod
    def jenis(self) -> str:
        """Mengembalikan nama jenis kendaraan."""

    @abstractmethod
    def tarif_per_jam(self) -> int:
        """Mengembalikan tarif dasar per jam dalam Rupiah."""

    @abstractmethod
    def slot_dibutuhkan(self) -> int:
        """Mengembalikan jumlah slot parkir yang dibutuhkan."""

    @abstractmethod
    def hitung_biaya(self, durasi_jam: int) -> int:
        """Menghitung total biaya parkir secara polymorphic berdasarkan durasi jam."""

    def info_singkat(self) -> str:
        return (
            f"[{self.jenis()}] {self._plat_nomor} | "
            f"{self._merk} ({self._warna}) | "
            f"{self.slot_dibutuhkan()} slot"
        )

    def __str__(self) -> str:
        return self.info_singkat()


class Motor(Kendaraan):
    """Subkelas kendaraan roda dua."""

    TARIF_JAM_PERTAMA = 2000
    TARIF_JAM_BERIKUTNYA = 1000

    def jenis(self) -> str:
        return "Motor"

    def tarif_per_jam(self) -> int:
        return self.TARIF_JAM_BERIKUTNYA

    def slot_dibutuhkan(self) -> int:
        return 1

    def hitung_biaya(self, durasi_jam: int) -> int:
        jam = max(1, durasi_jam)
        return self.TARIF_JAM_PERTAMA + (jam - 1) * self.TARIF_JAM_BERIKUTNYA


class Mobil(Kendaraan):
    """Subkelas kendaraan penumpang roda empat."""

    TARIF_JAM_PERTAMA = 5000
    TARIF_JAM_BERIKUTNYA = 3000

    def jenis(self) -> str:
        return "Mobil"

    def tarif_per_jam(self) -> int:
        return self.TARIF_JAM_BERIKUTNYA

    def slot_dibutuhkan(self) -> int:
        return 2

    def hitung_biaya(self, durasi_jam: int) -> int:
        jam = max(1, durasi_jam)
        return self.TARIF_JAM_PERTAMA + (jam - 1) * self.TARIF_JAM_BERIKUTNYA


class MobilListrik(Mobil):
    """Multi-level inheritance dari Mobil dengan insentif diskon 20%."""

    DISKON_RAMAH_LINGKUNGAN = 0.20

    def __init__(
        self, plat_nomor: str, merk: str, warna: str, kapasitas_baterai_kwh: float = 60.0
    ) -> None:
        super().__init__(plat_nomor, merk, warna)
        if kapasitas_baterai_kwh <= 0:
            raise ValueError("Kapasitas baterai harus lebih dari 0 kWh.")
        self._kapasitas_baterai_kwh = kapasitas_baterai_kwh

    @property
    def kapasitas_baterai_kwh(self) -> float:
        return self._kapasitas_baterai_kwh

    def jenis(self) -> str:
        return "Mobil Listrik"

    def hitung_biaya(self, durasi_jam: int) -> int:
        biaya_normal = super().hitung_biaya(durasi_jam)
        setelah_diskon = biaya_normal * (1 - self.DISKON_RAMAH_LINGKUNGAN)
        return int(round(setelah_diskon))

    def info_singkat(self) -> str:
        return f"{super().info_singkat()} | {self._kapasitas_baterai_kwh:.0f} kWh (-20% EV)"


class Truk(Kendaraan):
    """Subkelas kendaraan niaga berat dengan tarif tambahan per sumbu roda."""

    TARIF_DASAR_PER_JAM = 10000
    BIAYA_PER_SUMBU = 2500

    def __init__(self, plat_nomor: str, merk: str, warna: str, jumlah_sumbu: int = 2) -> None:
        super().__init__(plat_nomor, merk, warna)
        if jumlah_sumbu < 2:
            raise ValueError("Jumlah sumbu truk minimal 2.")
        self._jumlah_sumbu = jumlah_sumbu

    @property
    def jumlah_sumbu(self) -> int:
        return self._jumlah_sumbu

    def jenis(self) -> str:
        return "Truk"

    def tarif_per_jam(self) -> int:
        return self.TARIF_DASAR_PER_JAM + (self._jumlah_sumbu - 2) * self.BIAYA_PER_SUMBU

    def slot_dibutuhkan(self) -> int:
        return 4

    def hitung_biaya(self, durasi_jam: int) -> int:
        jam = max(1, durasi_jam)
        return jam * self.tarif_per_jam()

    def info_singkat(self) -> str:
        return f"{super().info_singkat()} | {self._jumlah_sumbu} sumbu"
