from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from users.views import HomeView  # Assure-toi que HomeView existe

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),  # Page d'accueil
    path('users/', include(('users.urls', 'users'), namespace='users')),
    path('hotels/', include(('hotels.urls', 'hotels'), namespace='hotels')),
    path('reservations/', include(('reservations.urls', 'reservations'), namespace='reservations')),
    path('payments/', include(('payments.urls', 'payments'), namespace='payments')),
    path('dashboard/', include(('dashboard.urls', 'dashboard'), namespace='dashboard')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
