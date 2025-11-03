from django.shortcuts import render

# Create your views here.
def dash_dashboard_view(request):
    return render(request, 'dashboards_dash/dashboard.html',{})

