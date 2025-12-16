# movies/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
import os
import requests
from requests.exceptions import ConnectionError, Timeout, RequestException
from django.conf import settings
from .forms import SignUpForm

# TMDB Configuration (read from settings)
TMDB_API_KEY = getattr(settings, "TMDB_API_KEY", "")
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"

# Helper Function for TMDB API


def fetch_tmdb(endpoint, params=None):
    """Reusable TMDB API call with error handling"""
    if params is None:
        params = {}
    params["api_key"] = TMDB_API_KEY
    params["language"] = "en-US"

    url = f"{TMDB_BASE_URL}/{endpoint}"
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except (ConnectionError, Timeout) as e:
        print(f"⚠️ TMDB connection error: {e}")
        return {}

    except RequestException as e:
        print(f"⚠️ TMDB request failed: {e}")
        return {}

# Home, Movies, and Category Views


def home_view(request):
    """Homepage showing trending, popular, and upcoming movies"""
    trending = fetch_tmdb("trending/movie/week").get("results", [])[:10]
    popular = fetch_tmdb("movie/popular").get("results", [])[:10]
    upcoming = fetch_tmdb("movie/upcoming").get("results", [])[:10]

    context = {
        "trending_movies": trending,
        "popular_movies": popular,
        "upcoming_movies": upcoming,
        "section": "Home",
    }
    return render(request, "home.html", context)


def movies_view(request):
    """Browse all popular movies"""
    movies = fetch_tmdb("discover/movie", {"sort_by": "popularity.desc"}).get("results", [])

    context = {"movies": movies, "section": "All Movies"}

    return render(request, "movies.html", context)


def popular_movies(request):
    movies = fetch_tmdb("movie/popular").get("results", [])
    return render(request, "dashboard.html", {"movies": movies})


def top_rated_movies(request):
    movies = fetch_tmdb("movie/top_rated").get("results", [])
    return render(request, "dashboard.html", {"movies": movies, "section": "Top Rated Movies"})


def upcoming_movies(request):
    movies = fetch_tmdb("movie/upcoming").get("results", [])
    return render(request, "dashboard.html", {"movies": movies, "section": "Upcoming Movies"})


def now_playing_movies(request):
    movies = fetch_tmdb("movie/now_playing").get("results", [])
    return render(request, "dashboard.html", {"movies": movies, "section": "Now Playing"})


# --------------------------------------------------------------------
# Search
# --------------------------------------------------------------------
def search_view(request):
    """Search for movies on TMDB"""
    query = request.GET.get("q", "")
    movies = []
    if query:
        data = fetch_tmdb("search/movie", {"query": query})
        movies = data.get("results", [])

    paginator = Paginator(movies, 12)
    page_number = request.GET.get("page", 1)
    movies_page = paginator.get_page(page_number)

    context = {"query": query, "movies": movies_page}
    return render(request, "search.html", context)


# --------------------------------------------------------------------
# Movie Detail (with trailer support 🎬)
# --------------------------------------------------------------------
def movie_detail_view(request, movie_id):
    """Fetch movie details, cast, recommendations, and trailer"""
    movie = fetch_tmdb(f"movie/{movie_id}", {"append_to_response": "credits,recommendations"})
    if not movie:
        messages.error(request, "Movie not found.")
        return redirect("home")

    # ✅ Fetch trailer/teaser videos
    videos_data = fetch_tmdb(f"movie/{movie_id}/videos")
    trailer_key = None
    for video in videos_data.get("results", []):
        if video["type"] in ["Trailer", "Teaser"] and video["site"] == "YouTube":
            trailer_key = video["key"]
            break

    context = {
        "movie": movie,
        "poster_url": f"{TMDB_IMAGE_URL}{movie.get('poster_path')}" if movie.get("poster_path") else "",
        "cast": movie.get("credits", {}).get("cast", [])[:10],
        "crew": movie.get("credits", {}).get("crew", [])[:5],
        "recommendations": movie.get("recommendations", {}).get("results", [])[:6],
        "trailer_key": trailer_key,
    }
    return render(request, "movie_detail.html", context)


# --------------------------------------------------------------------
# Recommendation View
# --------------------------------------------------------------------
def recommend_view(request, movie_id):
    data = fetch_tmdb(f"movie/{movie_id}/recommendations")
    recommendations = data.get("results", [])
    return render(request, "recomendation.html", {"recommendations": recommendations})


# --------------------------------------------------------------------
# Authentication
# --------------------------------------------------------------------
def signup_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect("dashboard")
    else:
        form = SignUpForm()

    return render(request, "signup.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("home")


# --------------------------------------------------------------------
# Dashboard + Profile
# --------------------------------------------------------------------
@login_required
def dashboard_view(request):
    trending = fetch_tmdb("trending/movie/day").get("results", [])[:10]
    recommended = fetch_tmdb("movie/top_rated").get("results", [])[:10]

    context = {
        "favorites": trending,
        "recently_watched": recommended,
        "recommended_for_you": recommended,
        "section": "Dashboard",
    }
    return render(request, "dashboard.html", context)


@login_required
def profile_settings(request):
    return render(request, "profile_settings.html")


def tv_shows_view(request):
    """List popular TV shows via TMDB"""
    shows = fetch_tmdb("tv/popular").get("results", [])
    context = {"shows": shows, "section": "Popular TV Shows"}
    return render(request, "tv_shows.html", context)


def tv_detail_view(request, tv_id):
    """
    TV show detail: info, cast, recommendations, and trailer.
    Uses:
      - /tv/{id}?append_to_response=aggregate_credits,recommendations,videos
    """
    tv = fetch_tmdb(
        f"tv/{tv_id}",
        {"append_to_response": "aggregate_credits,recommendations,videos"}
    )
    if not tv:
        messages.error(request, "TV show not found.")
        return redirect("home")

    # Find a YouTube Trailer/Teaser if available
    trailer_key = None
    for v in tv.get("videos", {}).get("results", []):
        if v.get("site") == "YouTube" and v.get("type") in ["Trailer", "Teaser"]:
            trailer_key = v.get("key")
            break

    context = {
        "tv": tv,
        "poster_url": f"https://image.tmdb.org/t/p/w500{tv.get('poster_path')}" if tv.get("poster_path") else "",
        "cast": tv.get("aggregate_credits", {}).get("cast", [])[:12],
        "crew": tv.get("aggregate_credits", {}).get("crew", [])[:6],
        "recommendations": tv.get("recommendations", {}).get("results", [])[:8],
        "trailer_key": trailer_key,
    }
    return render(request, "tv_detail.html", context)


@login_required
def watch_movie_view(request, movie_id):
    """Dedicated 'Watch' page for full movie playback."""
    movie = fetch_tmdb(f"movie/{movie_id}")
    if not movie:
        messages.error(request, "Movie not found.")
        return redirect("home")

    # Example file (local or hosted)
    movie_file_url = f"/media/movies/{movie_id}.mp4"
    if not os.path.exists(f"media/movies/{movie_id}.mp4"):
        movie_file_url = "/media/movies/spirited_away.mp4"  # fallback file

    context = {
        "movie": movie,
        "movie_file_url": movie_file_url,
    }
    return render(request, "watch_movie.html", context)
