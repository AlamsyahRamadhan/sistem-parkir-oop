"""Unit tests untuk memverifikasi Inheritance, Polymorphism, dan logika AreaParkir."""

from __future__ import annotations

import unittest

from kendaraan import Kendaraan, Mobil, MobilListrik, Motor, Truk
from sistem_parkir import AreaParkir


class TestKendaraanOOP(unittest.TestCase):
    def test_inheritance_hierarchy(self) -> None:
        self.assertTrue(issubclass(Motor, Kendaraan))
        self.assertTrue(issubclass(Mobil, Kendaraan))
        self.assertTrue(issubclass(MobilListrik, Mobil))
        self.assertTrue(issubclass(MobilListrik, Kendaraan))
        self.assertTrue(issubclass(Truk, Kendaraan))

    def test_abstract_base_cannot_be_instantiated(self) -> None:
        with self.assertRaises(TypeError):
            Kendaraan("B 1 AA", "Test", "Hitam")  # type: ignore[abstract]

    def test_polymorphic_fee_calculation(self) -> None:
        armada: list[Kendaraan] = [
            Motor("B 1001 AA", "Honda", "Hitam"),
            Mobil("B 1002 BB", "Toyota", "Putih"),
            MobilListrik("B 1003 CC", "Hyundai", "Biru", kapasitas_baterai_kwh=72),
            Truk("B 1004 DD", "Mitsubishi", "Kuning", jumlah_sumbu=3),
        ]
        hasil = [k.hitung_biaya(3) for k in armada]
        # Motor: 2000 + 2*1000 = 4000
        # Mobil: 5000 + 2*3000 = 11000
        # MobilListrik: 11000 * 0.8 = 8800
        # Truk (3 sumbu): 3 * (10000 + 2500) = 37500
        self.assertEqual(hasil, [4000, 11000, 8800, 37500])

    def test_minimum_one_hour_charge(self) -> None:
        motor = Motor("B 1 A", "Yamaha", "Merah")
        self.assertEqual(motor.hitung_biaya(0), 2000)

    def test_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            Motor("   ", "Honda", "Hitam")
        with self.assertRaises(ValueError):
            MobilListrik("B 9 EV", "BYD", "Putih", kapasitas_baterai_kwh=0)
        with self.assertRaises(ValueError):
            Truk("B 8 TRK", "Hino", "Hijau", jumlah_sumbu=1)


class TestAreaParkir(unittest.TestCase):
    def test_checkin_checkout_and_revenue(self) -> None:
        area = AreaParkir("Uji Coba", total_slot=10)
        ev = MobilListrik("B 9012 EV", "Ioniq 5", "Abu", 72)
        motor = Motor("B 1234 XY", "Vario", "Hitam")

        t1 = area.masuk(ev)
        t2 = area.masuk(motor)
        self.assertEqual(t1.kode_tiket, "PKR-0001")
        self.assertEqual(t2.kode_tiket, "PKR-0002")
        self.assertEqual(area.slot_terpakai, 3)
        self.assertEqual(area.slot_tersedia, 7)

        keluar_ev = area.keluar("b 9012 ev", durasi_jam=2)
        # Mobil 2 jam = 5000 + 3000 = 8000; EV diskon 20% = 6400
        self.assertEqual(keluar_ev.total_biaya, 6400)
        self.assertEqual(area.slot_terpakai, 1)
        self.assertEqual(area.total_pendapatan(), 6400)
        self.assertIn("PKR-0001", area.cetak_struk(keluar_ev))

    def test_duplicate_plate_rejected(self) -> None:
        area = AreaParkir("Uji Coba", total_slot=10)
        area.masuk(Motor("B 1234 XY", "Vario", "Hitam"))
        with self.assertRaises(ValueError):
            area.masuk(Motor("b 1234 xy", "Beat", "Merah"))

    def test_capacity_limit_enforced(self) -> None:
        area = AreaParkir("Mini", total_slot=3)
        with self.assertRaises(OverflowError):
            area.masuk(Truk("F 1 TRK", "Canter", "Kuning", jumlah_sumbu=2))

    def test_checkout_missing_plate_raises_key_error(self) -> None:
        area = AreaParkir("Uji Coba", total_slot=5)
        with self.assertRaises(KeyError):
            area.keluar("Z 9999 XX")


if __name__ == "__main__":
    unittest.main()
