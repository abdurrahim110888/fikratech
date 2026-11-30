from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        SUPERADMIN = 'superadmin', 'Super Admin'
        ADMIN = 'admin', 'Admin'
        BENDAHARA = 'bendahara', 'Bendahara'
        GURU_MAPEL = 'guru_mapel', 'Guru Mapel'
        GURU_WALI = 'guru_wali', 'Guru Wali'
        WALI_MURID = 'wali_murid', 'Wali Murid/Santri'

    role = models.CharField(max_length=20, choices=Role.choices, default='guru_mapel')
    sekolah = models.ForeignKey('core.Sekolah', on_delete=models.CASCADE,
                                null=True, blank=True)