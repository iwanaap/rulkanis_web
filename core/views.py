from django.shortcuts import render
from django.conf import settings
from blog.models import Post

def home(request):
    context = {
        'latest_posts': Post.objects.all()[:3],  # Últimos 3 posts
    }
    return render(request, 'core/index.html', context)

def how_to_play(request):
    return render(request, 'core/how_to_play.html')

def about(request):
    return render(request, 'core/about.html')

from django.core.mail import send_mail
from django.contrib import messages
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message = f"Mensaje de {name} ({email}):\n\n{form.cleaned_data['message']}"
            
            try:
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=email,
                    recipient_list=[settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )
                messages.success(
                    request,
                    '¡Gracias por contactarnos! Tu mensaje ha sido enviado correctamente. Nos pondremos en contacto contigo lo antes posible.'
                )
                form = ContactForm()  # Limpiar el formulario
            except Exception as e:
                messages.error(
                    request,
                    'Lo sentimos, hubo un error al enviar el mensaje. Por favor, inténtalo de nuevo o contáctanos directamente por nuestras redes sociales.'
                )
    else:
        form = ContactForm()
    
    return render(request, 'core/contact.html', {'form': form})
