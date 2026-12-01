from datetime import timedelta

from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import User
from core.models import Sekolah
from .models import ServerSekolah
from .forms import ServerSekolahForm

pemilik = user_passes_test(lambda u: u.is_superuser, login_url='login')


@login_required
@pemilik
def dashboard(request):
    hari_ini = timezone.localdate()
    aktif = Sekolah.objects.filter(aktif=True, berlaku_sampai__gte=hari_ini)
    ctx = {
        'menu': 'dashboard',
        'total': Sekolah.objects.count(),
        'aktif': aktif.count(),
        'hampir': aktif.filter(
            berlaku_sampai__lte=hari_ini + timedelta(days=30)
        ).count(),
        'kedaluwarsa': Sekolah.objects.filter(
            berlaku_sampai__lt=hari_ini
        ).count(),
        'total_user': User.objects.filter(sekolah__isnull=False).count(),
    }
    return render(request, 'pengembang/dashboard.html', ctx)


@login_required
@pemilik
def sekolah_list(request):
    q = request.GET.get('q', '')
    data = Sekolah.objects.select_related('paket').annotate(
        jml_user=Count('user')
    )
    if q:
        data = data.filter(nama__icontains=q)

    return render(request, 'pengembang/sekolah_list.html', {
        'menu': 'sekolah',
        'data': data,
        'q': q,
    })


@login_required
@pemilik
@require_POST
def masuk_sekolah(request, pk):
    sekolah = get_object_or_404(Sekolah, pk=pk)
    request.session['sekolah_id'] = sekolah.pk
    return redirect('dashboard')


@login_required
@pemilik
@require_POST
def keluar_sekolah(request):
    request.session.pop('sekolah_id', None)
    return redirect('pengembang:dashboard')


@login_required
@pemilik
def segera(request, nama):
    judul = {
        'pembayaran': 'Pembayaran',
        'monitoring': 'Monitoring Server',
        'backup': 'Backup & Restore',
    }.get(nama, 'Fitur')

    return render(request, 'pengembang/segera.html', {
        'menu': nama,
        'judul': judul,
    })


@login_required
@pemilik
def server_list(request):
    data = ServerSekolah.objects.select_related(
        'sekolah'
    ).all().order_by('-diperbarui')

    return render(request, 'pengembang/server_list.html', {
        'menu': 'server',
        'data': data,
        'total_server': data.count(),
        'online': data.filter(status_koneksi='online').count(),
        'offline': data.filter(status_koneksi='offline').count(),
        'belum': data.filter(status_instalasi='belum').count(),
    })


@login_required
@pemilik
def server_tambah(request):
    if request.method == 'POST':
        form = ServerSekolahForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pengembang:server')
    else:
        form = ServerSekolahForm()

    return render(request, 'pengembang/server_form.html', {
        'menu': 'server',
        'form': form,
        'judul': 'Tambah Server VPS',
    })


@login_required
@pemilik
def server_edit(request, pk):
    server = get_object_or_404(ServerSekolah, pk=pk)

    if request.method == 'POST':
        form = ServerSekolahForm(request.POST, instance=server)
        if form.is_valid():
            form.save()
            return redirect('pengembang:server')
    else:
        form = ServerSekolahForm(instance=server)

    return render(request, 'pengembang/server_form.html', {
        'menu': 'server',
        'form': form,
        'judul': 'Edit Server VPS',
        'server': server,
    })
