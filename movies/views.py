from django.shortcuts import render, get_object_or_404
from .models import Theater, Movie, Seats,Booking
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError

def movie_list(request):
    search_query = request.GET.get('search', '')
    if search_query:
        movies = Movie.objects.filter(name__icontains=search_query)
    else:
        movies = Movie.objects.all()
    return render(request, 'movies/movie_list.html', {'movies': movies, 'search_query': search_query})
def movie_detail(request):
    return render(request, "moviesmovie_detail.html")

def theater_list(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    theaters = Theater.objects.filter(movie=movie)
    return render(request, 'movies/theater_list.html', {'movie': movie, 'theaters': theaters})

def movie_detail(request, id):
    trailer_url = "https://www.youtube.com/watch?v=JGwWNGJdvx8"

    context = {
        "trailer_url": trailer_url
    }

    return render(request, "movies/movie_detail.html", context)

@login_required

def seat_selection(request, theater_id):

    theater = get_object_or_404(Theater, id=theater_id)
    seats = Seats.objects.filter(theater=theater)

    total_price = 0
    selected_seats = []

    if request.method == "POST":

        seat_ids = request.POST.getlist("seats")
        selected_seats = Seats.objects.filter(id__in=seat_ids)

        seat_price = 200
        total_price = len(selected_seats) * seat_price

    return render(request,'movies/seat_selection.html',{
        'seats':seats,
        'total_price':total_price,
        'selected_seats':selected_seats
    })

@login_required
def movie_list(request):
    return render(request, "movies/movie_detail.html")

import json
from django.http import JsonResponse

def book_seats(request):

    data = json.loads(request.body)
    seat_ids = data['seats']

    Seats.objects.filter(id__in=seat_ids).update(is_booked=True)

    return JsonResponse({"status":"success"})