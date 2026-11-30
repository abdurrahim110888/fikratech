from core.models import Sekolah


def sekolah_aktif(request):
    sekolah, mode_pengembang = None, False
    u = request.user
    if u.is_authenticated:
        if u.is_superuser:
            sid = request.session.get('sekolah_id')
            if sid:
                sekolah = Sekolah.objects.filter(pk=sid).first()
                mode_pengembang = sekolah is not None
        else:
            sekolah = u.sekolah
    return {'sekolah': sekolah, 'mode_pengembang': mode_pengembang}
