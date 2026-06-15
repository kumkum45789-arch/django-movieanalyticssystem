from django.db.models import Sum, Count
from django.db.models.functions import TruncHour
from django.utils import timezone
from datetime import timedelta
from movies.models import Booking


# 💰 Total Revenue
def total_revenue():
    return Booking.objects.filter(is_cancelled=False).aggregate(
        total=Sum('amount')
    )['total'] or 0


# 📅 Weekly Revenue
def weekly_revenue():
    last_week = timezone.now() - timedelta(days=7)

    return Booking.objects.filter(
        created_at__gte=last_week,
        is_cancelled=False
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0


# 🎬 Most Popular Movies
def popular_movies():
    return Booking.objects.values('movie__title').annotate(
        count=Count('id')
    ).order_by('-count')[:10]


# 🏟️ Busiest Theaters
def busiest_theaters():
    return Booking.objects.values('theater__name').annotate(
        count=Count('id')
    ).order_by('-count')


# ⏰ Peak Booking Hours
def peak_hours():
    return Booking.objects.annotate(
        hour=TruncHour('created_at')
    ).values('hour').annotate(
        count=Count('id')
    ).order_by('-count')


# ❌ Cancellation Rate (%)
def cancellation_rate():
    total = Booking.objects.count()
    cancelled = Booking.objects.filter(is_cancelled=True).count()

    return (cancelled / total * 100) if total else 0