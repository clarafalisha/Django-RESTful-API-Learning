from django.urls import path
from .views import *

urlpatterns = [
    path('openshops/', OpenShop.as_view(), name='openshop-list'),
    path('openshops/', OpenShop.as_view(), name='openshop-list'),
    path('openshops/<int:pk>/', OpenshopDetail.as_view(), name='openshop-detail'),
]