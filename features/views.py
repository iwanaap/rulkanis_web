from django.shortcuts import render

def features_list(request):
    features = [
        {
            'title': 'Aventura Épica',
            'description': 'Embárcate en una aventura llena de desafíos y descubrimientos.',
            'icon': 'fa-map-marked-alt',
        },
        {
            'title': 'Combate Estratégico',
            'description': 'Sistema de combate que combina estrategia y habilidad.',
            'icon': 'fa-chess',
        },
        {
            'title': 'Mundo Extenso',
            'description': 'Explora un vasto mundo lleno de secretos y misterios.',
            'icon': 'fa-globe',
        },
        {
            'title': 'Personalización',
            'description': 'Personaliza tu personaje y equipo a tu estilo.',
            'icon': 'fa-user-edit',
        },
    ]
    
    context = {
        'features': features,
    }
    return render(request, 'features/features_list.html', context)
