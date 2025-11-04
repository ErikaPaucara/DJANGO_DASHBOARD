from django.urls import path
from . import views

urlpatterns = [
    path("dash/", views.dash_dashboard_view, name="dash_dashboard"),
    path("plotly/", views.main_dashboard, name="main_dashboard"),
    path("matplotlib/", views.mostrar_grafico, name="matplotlib_dashboard"),
    path("seaborn/", views.grafico_seaborn_view, name="matplotlib_dashboard"),
    path("multipage/", views.multipage_dashboard, name="multipage_dashboard"),
]