from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

@login_required
def dashboard(request):
    if request.user.is_superuser and not request.session.get('sekolah_id'):
        return redirect('pengembang:dashboard')
    return render(request, 'dashboard.html')
