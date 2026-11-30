from functools import wraps
from django.core.exceptions import PermissionDenied
from django.shortcuts import render


def fitur_required(kode):
    def deco(view):
        @wraps(view)
        def wrapper(request, *args, **kwargs):
            sekolah = request.user.sekolah
            if sekolah is None or not sekolah.punya_fitur(kode):
                return render(request, 'fitur_terkunci.html', status=403)
            return view(request, *args, **kwargs)
        return wrapper
    return deco