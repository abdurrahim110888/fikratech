from django import forms
from core.models import Sekolah
from .models import ServerSekolah


class ServerSekolahForm(forms.ModelForm):
    class Meta:
        model = ServerSekolah
        fields = [
            'sekolah',
            'provider',
            'nama_server',
            'ip_public',
            'domain',
            'sistem_operasi',
            'cpu',
            'ram',
            'storage',
            'status_instalasi',
            'status_koneksi',
            'versi_aplikasi',
            'catatan',
        ]

        widgets = {
            'sekolah': forms.Select(attrs={'class': 'search'}),
            'provider': forms.TextInput(attrs={'class': 'search'}),
            'nama_server': forms.TextInput(attrs={'class': 'search'}),
            'ip_public': forms.TextInput(attrs={'class': 'search'}),
            'domain': forms.TextInput(attrs={'class': 'search'}),
            'sistem_operasi': forms.TextInput(attrs={'class': 'search'}),
            'cpu': forms.TextInput(attrs={'class': 'search'}),
            'ram': forms.TextInput(attrs={'class': 'search'}),
            'storage': forms.TextInput(attrs={'class': 'search'}),
            'status_instalasi': forms.Select(attrs={'class': 'search'}),
            'status_koneksi': forms.Select(attrs={'class': 'search'}),
            'versi_aplikasi': forms.TextInput(attrs={'class': 'search'}),
            'catatan': forms.Textarea(attrs={'class': 'search', 'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['sekolah'].queryset = Sekolah.objects.order_by('nama')
