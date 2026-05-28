from django.contrib import admin
from django.urls import path, include

from accounts.views import dashboard   # import dashboard view

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path('admin/', admin.site.urls),

    # HOME + COURSES
    path('', include('courses.urls')),

    # LOGIN / REGISTER
    path('accounts/', include('accounts.urls')),

    # PAYMENT
    path('payment/', include('payments.urls')),

    # DASHBOARD DIRECT URL
    path('dashboard/', dashboard, name='dashboard'),
    path('adminpanel/', include('adminpanel.urls')),

]

# media files
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)