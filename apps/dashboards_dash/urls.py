from django.urls import path
from . import views

urlpatterns = [
    path("dash/", views.dash_dashboard_view, name="dash_dashboard"),
]