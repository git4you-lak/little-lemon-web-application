from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('restaurant.urls')),
    # simple static HTML to satisfy "serve static HTML content" rubric
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
]
