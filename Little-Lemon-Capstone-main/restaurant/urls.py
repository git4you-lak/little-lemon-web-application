from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuItemViewSet, BookingViewSet, RegisterView, ObtainAuthTokenView
from rest_framework.authtoken import views as drf_views

router = DefaultRouter()
router.register('menu', MenuItemViewSet, basename='menu')
router.register('bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('', include(router.urls)),
    path('registration/', RegisterView.as_view(), name='registration'),
    path('token-auth/', ObtainAuthTokenView.as_view(), name='token-auth'),
]
