from django.urls import path
from .views import saludo, ProductoViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('saludo/', saludo),
]

urlpatterns += router.urls