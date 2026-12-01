from django.contrib import admin
from .models import ServerSekolah


@admin.register(ServerSekolah)
class ServerSekolahAdmin(admin.ModelAdmin):
    list_display = (
        'sekolah',
        'provider',
        'ip_public',
        'domain',
        'status_instalasi',
        'status_koneksi',
        'terakhir_terhubung',
    )

    list_filter = (
        'status_instalasi',
        'status_koneksi',
        'provider',
    )

    search_fields = (
        'sekolah__nama',
        'ip_public',
        'domain',
    )

    readonly_fields = (
        'dibuat',
        'diperbarui',
    )
