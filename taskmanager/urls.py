from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from tasks.views import register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/tasks/', permanent=False)),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', register, name='register'),
    path('tasks/', include('tasks.urls')),
]