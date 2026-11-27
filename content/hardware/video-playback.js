for (const video of document.querySelectorAll('.hardware-portfolio video[controls]')) {
    const player = document.createElement('div');
    player.className = 'hardware-video-player';

    const toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'hardware-video-toggle';
    toggle.setAttribute('aria-label', `Play or pause: ${video.getAttribute('aria-label')}`);

    video.before(player);
    player.append(video, toggle);

    toggle.addEventListener('click', () => {
        if (video.paused || video.ended) {
            video.play().catch(() => {});
        } else {
            video.pause();
        }
    });
}
