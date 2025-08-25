from django.contrib import admin
from .models import Album, Image

class ImageInline(admin.TabularInline):
    model = Image
    extra = 1
    fields = ('image', 'title', 'description', 'featured', 'order')

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'featured')
    list_filter = ('featured', 'created_at')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ImageInline]

@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'album', 'created_at', 'featured', 'order')
    list_filter = ('featured', 'album', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('featured', 'order')
    autocomplete_fields = ['album']
