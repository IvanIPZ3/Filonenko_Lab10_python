from django.shortcuts import render
from .models import Client, Phone, Tariff, Call


def index(request):
    """Main page: show all DB tables."""
    clients = Client.objects.all().order_by("client_id")
    phones = Phone.objects.select_related("client").order_by("phone_number")
    tariffs = Tariff.objects.all().order_by("tariff_id")
    calls = (
        Call.objects
        .select_related("phone__client", "tariff")
        .order_by("call_date", "call_id")
    )

    context = {
        "project_title": "Телефонна станція",
        "student_name": "Філоненко Іван Олександрович",
        "student_group": "ІПЗ-22009б",
        "clients": clients,
        "phones": phones,
        "tariffs": tariffs,
        "calls": calls,
    }
    return render(request, "phone_station/index.html", context)
