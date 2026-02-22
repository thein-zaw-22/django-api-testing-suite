from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import HealthView, ProductViewSet

router = DefaultRouter(trailing_slash=False)
router.register('products', ProductViewSet, basename='products')

urlpatterns = [
    path('health', HealthView.as_view(), name='health'),
    path('auth/login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('', include(router.urls)),
]
