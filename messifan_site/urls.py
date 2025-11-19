"""
URL configuration for messifan_site project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('stats/', include('apps.stats_content.urls')),
    path('profile/', include('apps.player_profile.urls')),
    path('discussion/', include('apps.fan_discussion.urls')),
    path('memories/', include('apps.fan_memories.urls')),
    path('gaming/', include('apps.gaming_corner.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)