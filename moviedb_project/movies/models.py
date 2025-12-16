from django.db import models
"""models.py - Example Models for Django Movie Recommendation System"""
from django.contrib.auth.models import User
from django.utils import timezone


class Genre(models.Model):
    """Movie genre"""
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Person(models.Model):
    """Actor, Director, etc."""
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    profile_image = models.URLField(blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name


class Movie(models.Model):
    """Movie model"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    poster_url = models.URLField()
    backdrop_url = models.URLField(blank=True)
    trailer_url = models.URLField(blank=True)

    release_date = models.DateField()
    release_year = models.IntegerField()
    duration = models.CharField(max_length=50)  # e.g., "2h 28min"

    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)

    genres = models.ManyToManyField(Genre, related_name='movies')
    director = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, related_name='directed_movies')
    cast = models.ManyToManyField(Person, related_name='acted_movies', blank=True)

    is_trending = models.BooleanField(default=False)
    is_popular = models.BooleanField(default=False)
    is_free = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-release_date']

    def __str__(self):
        return f"{self.title} ({self.release_year})"


class Favorite(models.Model):
    """User's favorite movies"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='favorited_by')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'movie')
        ordering = ['-added_at']

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class Watchlist(models.Model):
    """User's watchlist"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watchlist')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='in_watchlist')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'movie')
        ordering = ['-added_at']

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class RecentlyWatched(models.Model):
    """User's recently watched movies"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recently_watched')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    watched_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ('user', 'movie')
        ordering = ['-watched_at']

    def __str__(self):
        return f"{self.user.username} watched {self.movie.title}"


class UserProfile(models.Model):
    """Extended user profile"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    bio = models.TextField(blank=True)
    favorite_genres = models.ManyToManyField(Genre, blank=True)

    def __str__(self):
        return f"{self.user.username}'s profile"
