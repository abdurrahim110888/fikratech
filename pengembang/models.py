
from django.db import models
from core.models import Sekolah


class ServerSekolah(models.Model):

    STATUS_INSTALASI = [
        ('belum', 'Belum Diinstal'),
        ('proses', 'Sedang Diinstal'),
        ('berhasil', 'Berhasil'),
        ('gagal', 'Gagal'),
    ]

    STATUS_KONEKSI = [
        ('belum', 'Belum Terhubung'),
        ('online', 'Online'),
        ('offline', 'Offline'),
    ]

    sekolah = models.OneToOneField(
        Sekolah,
        on_delete=models.CASCADE,
        related_name='server'
    )

    provider = models.CharField(
        max_length=100,
        default='VPSHosting.id'
    )

    nama_server = models.CharField(max_length=150, blank=True)

    ip_public = models.GenericIPAddressField(
        protocol='IPv4',
        blank=True,
        null=True
    )

    domain = models.CharField(max_length=255, blank=True)

    sistem_operasi = models.CharField(
        max_length=100,
        default='Ubuntu'
    )

    cpu = models.CharField(max_length=50, blank=True)
    ram = models.CharField(max_length=50, blank=True)
    storage = models.CharField(max_length=50, blank=True)

    status_instalasi = models.CharField(
        max_length=20,
        choices=STATUS_INSTALASI,
        default='belum'
    )

    status_koneksi = models.CharField(
        max_length=20,
        choices=STATUS_KONEKSI,
        default='belum'
    )

    versi_aplikasi = models.CharField(
        max_length=50,
        blank=True
    )

    terakhir_terhubung = models.DateTimeField(
        blank=True,
        null=True
    )

    catatan = models.TextField(blank=True)

    dibuat = models.DateTimeField(auto_now_add=True)
    diperbarui = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.sekolah.nama} - {self.ip_public or 'Belum ada IP'}"

