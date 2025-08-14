from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Auth-related routes
    path('accounts/', include('accounts.urls')),

    # Modules
    path('hr/', include('employees.urls', namespace='hr')),
    # path('payroll/', include('payroll.urls')),
    # path('leave/', include('leave.urls')),
    # path('operations/', include('operations.urls')),
    # path('helpcenter/', include('helpcenter.urls')),

    # Dashboard (default home page)
    path('', include(('core.urls', 'core'), namespace='core')),
]

# Serve media files (e.g., profile pics)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
