from django.shortcuts import render, get_object_or_404
from .models import Album, Image

def gallery_list(request):
    albums = Album.objects.all()
    featured_images = Image.objects.filter(featured=True)[:8]
    context = {
        'albums': albums,
        'featured_images': featured_images,
    }
    return render(request, 'gallery/gallery_list.html', context)

def album_detail(request, slug):
    album = get_object_or_404(Album, slug=slug)
    images = album.images.all().order_by('order', '-created_at')
    context = {
        'album': album,
        'images': images,
    }
    return render(request, 'gallery/album_detail.html', context)
