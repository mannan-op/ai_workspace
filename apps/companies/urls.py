from django.urls import path
from .views import companyViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'companies', companyViewSet)

urlpatterns = router.urls
