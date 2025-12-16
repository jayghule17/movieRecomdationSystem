from django.contrib import admin
from .models import Genre, Person, Movie, Favorite, Watchlist, RecentlyWatched, UserProfile

# Register all models with default admin interface
admin.site.register(Genre)
admin.site.register(Person)
admin.site.register(Movie)
admin.site.register(Favorite)
admin.site.register(Watchlist)
admin.site.register(RecentlyWatched)
admin.site.register(UserProfile)
