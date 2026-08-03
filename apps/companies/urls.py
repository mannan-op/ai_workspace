from django.urls import path
from .views import CompanyListCreateAPIView, CompanyRetrieveUpdateDestroyAPIView

urlpatterns = [
    path("", CompanyListCreateAPIView.as_view(), name="company-list"),
    path("<int:pk>/", CompanyRetrieveUpdateDestroyAPIView.as_view(), name="company-detail"),
]