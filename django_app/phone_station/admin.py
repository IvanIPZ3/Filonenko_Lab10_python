from django.contrib import admin
from .models import Client, Phone, Tariff, Call


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("client_id", "client_type", "last_name", "first_name", "middle_name", "address")
    list_filter = ("client_type",)
    search_fields = ("last_name", "first_name", "address")


@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ("phone_number", "client")
    search_fields = ("phone_number", "client__last_name")


@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ("tariff_id", "call_type", "price_per_minute")
    list_filter = ("call_type",)


@admin.register(Call)
class CallAdmin(admin.ModelAdmin):
    list_display = ("call_id", "call_date", "phone", "minutes", "tariff")
    list_filter = ("call_date", "tariff__call_type")
    search_fields = ("phone__phone_number", "phone__client__last_name")
