const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');

menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!open));
  navigation?.classList.toggle('is-open', !open);
});

navigation?.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    menuButton?.setAttribute('aria-expanded', 'false');
    navigation.classList.remove('is-open');
  });
});

const instagramEmbed = document.querySelector('.instagram-media');

if (instagramEmbed) {
  const loadInstagramEmbed = () => {
    const embedScript = document.createElement('script');
    embedScript.src = 'https://www.instagram.com/embed.js';
    embedScript.async = true;
    embedScript.onload = () => window.instgrm?.Embeds?.process();
    document.head.append(embedScript);
  };

  if ('IntersectionObserver' in window) {
    const instagramObserver = new IntersectionObserver((entries) => {
      if (entries.some((entry) => entry.isIntersecting)) {
        instagramObserver.disconnect();
        loadInstagramEmbed();
      }
    }, { rootMargin: '300px' });

    instagramObserver.observe(instagramEmbed);
  } else {
    loadInstagramEmbed();
  }
}
