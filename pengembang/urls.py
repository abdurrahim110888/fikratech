from django.urls import path
from . import views

app_name = 'pengembang'
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('sekolah/', views.sekolah_list, name='sekolah'),
    path('sekolah/<int:pk>/masuk/', views.masuk_sekolah, name='masuk'),
    path('keluar-sekolah/', views.keluar_sekolah, name='keluar'),
    path('server/', views.server_list, name='server'),
   path('server/tambah/', views.server_tambah, name='server_tambah'),
    path('server/<int:pk>/edit/', views.server_edit, name='server_edit'),
    path('segera/<slug:nama>/', views.segera, name='segera'),
]
