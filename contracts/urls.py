from django.urls import path
from . import views

urlpatterns = [
    path("", views.contract_list, name="contract_list"),
    path("create/", views.contract_create, name="contract_create"),
]

