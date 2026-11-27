const gallery = document.querySelector('.aircraft-video-gallery');
const slides = [...gallery.querySelectorAll('figure')];
const controls = gallery.querySelector('.aircraft-video-controls');
const [previous, next] = controls.querySelectorAll('button');
const status = controls.querySelector('[role="status"]');
let current = 0;

function showVideo(index) {
    slides[current].querySelector('video').pause();
    slides[current].hidden = true;
    current = (index + slides.length) % slides.length;
    slides[current].hidden = false;

    const caption = slides[current].querySelector('figcaption').textContent;
    status.textContent = `${caption} · ${current + 1} of ${slides.length}`;
}

if (slides.length > 1) {
    slides.slice(1).forEach((slide) => { slide.hidden = true; });
    showVideo(0);
    gallery.classList.add('is-enhanced');
    controls.hidden = false;

    previous.addEventListener('click', () => showVideo(current - 1));
    next.addEventListener('click', () => showVideo(current + 1));
    controls.addEventListener('keydown', (event) => {
        if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
            event.preventDefault();
            showVideo(current + (event.key === 'ArrowLeft' ? -1 : 1));
        }
    });
}
