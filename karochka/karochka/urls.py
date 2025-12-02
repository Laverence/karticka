from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('core/', include('core.urls', namespace='core')),
    path('news/', include('news.urls', namespace='news')),
    path('', include('visitka.urls', namespace='visitka')),
]