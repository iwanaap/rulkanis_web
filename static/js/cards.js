document.addEventListener('DOMContentLoaded', function() {
    // Obtener todas las cartas
    const cards = document.querySelectorAll('.card-container');

    // Añadir evento de click a cada carta
    cards.forEach(card => {
        card.addEventListener('click', function() {
            // Si estamos en un dispositivo móvil (sin hover)
            if (!window.matchMedia('(hover: hover)').matches) {
                // Toggle de la clase flipped
                this.classList.toggle('flipped');
            }
        });
    });

    // Manejar el toque fuera de las cartas para cerrarlas
    document.addEventListener('click', function(e) {
        if (!e.target.closest('.card-container')) {
            cards.forEach(card => {
                card.classList.remove('flipped');
            });
        }
    });
});