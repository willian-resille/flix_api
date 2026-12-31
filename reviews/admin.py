from django.contrib import admin
from reviews.models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('movie', 'stars', 'created_at', 'updated_at')
    search_fields = ('movie__title',)
    list_filter = ('stars', 'created_at', 'updated_at')
# Register your models here.
