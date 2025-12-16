from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),

    # Collections
    path("movies/", views.movies_view, name="movies"),
    path("popular/", views.popular_movies, name="popular_movies"),
    path("top-rated/", views.top_rated_movies, name="top_rated_movies"),
    path("upcoming/", views.upcoming_movies, name="upcoming_movies"),
    path("now-playing/", views.now_playing_movies, name="now_playing_movies"),

    # Detail + recs
    path("movie/<int:movie_id>/", views.movie_detail_view, name="movie_detail"),
    path("movie/<int:movie_id>/recommendations/", views.recommend_view, name="recommendations"),

    # Search
    path("search/", views.search_view, name="search"),

    # Auth / user
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("profile/", views.profile_settings, name="profile_settings"),


    path("tv-shows/", views.tv_shows_view, name="tv_shows"),
    path("tv/<int:tv_id>/", views.tv_detail_view, name="tv_detail"),
    path("watch/<int:movie_id>/", views.watch_movie_view, name="watch_movie"),


    # TV / People (optional lists)
    # path("tv-shows/", views.tv_shows_view, name="tv_shows"),
    # path("people/", views.people_view, name="people"),
]
