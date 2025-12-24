window.addEventListener('scroll', function() {
    const header = document.getElementById('main-header');
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    } else {
        header.classList.remove('scrolled');
    }
});
// Auto-play video when it comes into view
document.addEventListener("DOMContentLoaded", function() {
    const video = document.getElementById("storyVideo");

    if (video) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                // If video is visible on screen
                if (entry.isIntersecting) {
                    video.play();
                } else {
                    // Optional: Pause when scrolled away to save battery/performance
                    video.pause();
                }
            });
        }, { threshold: 0.5 }); // Trigger when 50% of the video is visible

        observer.observe(video);
    }
});