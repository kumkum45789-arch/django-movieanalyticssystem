# from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.core.cache import cache
from .services import *

def admin_dashboard(request):

    if not request.user.is_authenticated or not request.user.is_staff:
        return render(request, "403.html")

    data = cache.get("dashboard_data")

    if not data:
        data = {
            "total_revenue": total_revenue(),
            "weekly_revenue": weekly_revenue(),
            "popular_movies": list(popular_movies()),
            "busiest_theaters": list(busiest_theaters()),
            "peak_hours": list(peak_hours()),
            "cancellation_rate": cancellation_rate(),
        }

        cache.set("dashboard_data", data, 300)

    return render(request, "admin_dashboard.html", data)
