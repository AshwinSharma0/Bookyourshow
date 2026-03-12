from django.contrib import admin
from .models import Movie, Theater, Seats, Booking

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'cast', 'description')
    search_fields = ('name',)
@admin.register(Theater)
class TheaterAdmin(admin.ModelAdmin):
    list_display = ('name', 'movie', 'time')
    search_fields = ('name', 'movie__name')
@admin.register(Seats)
class SeatsAdmin(admin.ModelAdmin):
    list_display = ('theater', 'seat_number', 'is_booked')
    search_fields = ('seat_number',)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'theater', 'seat', 'booking_time')
    search_fields = ('user__username', 'theater__name')