from django.db import models
from django.utils import timezone


class Fitur(models.Model):
    kode = models.SlugField(unique=True)      # contoh: absensi, materi, raport
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


class Paket(models.Model):
    nama = models.CharField(max_length=50)
    harga_bulanan = models.PositiveIntegerField(default=0)
    fitur = models.ManyToManyField(Fitur, blank=True)

    def __str__(self):
        return self.nama


class Sekolah(models.Model):
    JENIS = [('sd', 'SD'), ('mi', 'MI'), ('smp', 'SMP'), ('mts', 'MTs'),
             ('sma', 'SMA'), ('ma', 'MA'), ('pesantren', 'Pesantren')]

    nama = models.CharField(max_length=150)
    kode = models.SlugField(unique=True, help_text='dipakai untuk subdomain, contoh: almuttaqin')
    jenis = models.CharField(max_length=20, choices=JENIS)
    alamat = models.TextField(blank=True)
    logo = models.ImageField(upload_to='logo/', blank=True)
    warna = models.CharField(max_length=7, default='#42b549')
    paket = models.ForeignKey(Paket, on_delete=models.PROTECT)
    berlaku_sampai = models.DateField()
    aktif = models.BooleanField(default=True)

    @property
    def langganan_aktif(self):
        return self.aktif and self.berlaku_sampai >= timezone.localdate()

    def punya_fitur(self, kode):
        return self.langganan_aktif and self.paket.fitur.filter(kode=kode).exists()

    def __str__(self):
        return self.nama


class TenantModel(models.Model):
    """Semua model data sekolah (Kelas, Siswa, Nilai, dll) mewarisi ini."""
    sekolah = models.ForeignKey(Sekolah, on_delete=models.CASCADE)

    class Meta:
        abstract = True