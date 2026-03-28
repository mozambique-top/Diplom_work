from django.contrib import admin
from .models import Location, CarDealer, Car, Customer, Order


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('id', 'city')
    search_fields = ('city',)


@admin.register(CarDealer)
class CarDealerAdmin(admin.ModelAdmin):
    list_display = ('id', 'car_dealer', 'phone', 'location', 'earnings', 'type')
    search_fields = ('car_dealer__username', 'phone', 'type')
    list_filter = ('location', 'type')


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'car_dealer', 'capacity', 'location', 'is_available', 'rent', 'img_preview')
    search_fields = ('name', 'rent')
    list_filter = ('is_available', 'location', 'car_dealer')


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'phone', 'location', 'type')
    search_fields = ('user__username', 'phone', 'type')
    list_filter = ('location', 'type')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'car_dealer', 'car', 'rent', 'days', 'is_complete')
    search_fields = ('user__username', 'car__name')
    list_filter = ('is_complete', 'car_dealer')