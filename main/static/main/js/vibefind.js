// Attraction data
const attractionsData = [
    { name: "Burj Khalifa", location: "Downtown Dubai", imageUrl: "https://www.visitdubai.com/-/media/gathercontent/poi/b/burj-khalifa/fallback-image/poi-burj-khalifa-3-dtcm-jun-2023.jpg", moreDetails: "https://www.visitdubai.com/en/places-to-visit/burj-khalifa" },
    { name: "Burj Al Arab", location: "Jumeirah", imageUrl: "https://www.visitdubai.com/-/media/gathercontent/article/b/burj-al-arab-facts/burj-al-arab-facts-hero.jpg", moreDetails: "https://www.visitdubai.com/en/articles/burj-al-arab-facts" },
    { name: "Palm Jumeirah", location: "Off the coast near Dubai Marina", imageUrl: "https://www.allsoppandallsopp.com/_next/image?url=https%3A%2F%2Fstrapiallsopp.s3.eu-west-1.amazonaws.com%2Flarge_dubai_palm_island_1_39a844fb92.jpg&w=3840&q=75", moreDetails: "https://www.visitdubai.com/en/places-to-visit/palm-jumeirah-2" },
    { name: "Dubai Marina", location: "Dubai Marina area", imageUrl: "https://mediaim.expedia.com/destination/1/67e287e9ebfba09b32b83e702574cd37.jpg", moreDetails: "https://www.visitdubai.com/en/explore-dubai/dubai-neighbourhoods/dubai-marina" },
    { name: "The Dubai Mall", location: "Downtown Dubai", imageUrl: "https://www.visitdubai.com/-/media/gathercontent/poi/t/the-dubai-mall/fallback-image/the-dubai-mall-poi-shutterstock.jpg", moreDetails: "https://www.visitdubai.com/en/places-to-visit/dubai-mall" },
    { name: "Dubai Fountain", location: "Downtown Dubai", imageUrl: "https://www.visitdubai.com/-/media/gathercontent/poi/t/the-dubai-fountain/fallback-image/the-dubai-fountain-3-getty.jpg?rev=af7340024a594188b2042ef75f24a2f8&cx=0.5&cy=0.5&cw=1556&ch=690", moreDetails: "https://www.visitdubai.com/en/places-to-visit/the-dubai-fountain" },
    { name: "Dubai Creek", location: "Old Dubai", imageUrl: "https://media.tacdn.com/media/attractions-splice-spp-674x446/15/10/1e/5d.jpg", moreDetails: "https://www.visitdubai.com/en/articles/one-day-at-dubai-creek" },
    { name: "Jumeirah Beach", location: "Jumeirah district", imageUrl: "https://www.visitdubai.com/-/media/images/leisure/neighbourhood-pages/jumeirah/fallback/neighbourhoods-jumeirah-header-dtcm-mar-2023.jpg", moreDetails: "https://www.visitdubai.com/en/explore-dubai/dubai-neighbourhoods/jumeirah" },
    { name: "Dubai Miracle Garden", location: "Dubailand area", imageUrl: "https://media-cdn.tripadvisor.com/media/attractions-splice-spp-674x446/09/b4/61/44.jpg", moreDetails: "https://www.visitdubai.com/en/places-to-visit/miracle-garden" },
    { name: "Mall of the Emirates", location: "Al Barsha district", imageUrl: "https://www.dayoutdubai.ae/blog/wp-content/uploads/2019/07/MAF_MOE-e1564222884519-1300x530-1.jpg", moreDetails: "https://www.visitdubai.com/en/places-to-visit/mall-of-the-emirates" }
];

// Initialize everything on DOM content loaded
window.addEventListener('DOMContentLoaded', () => {
    // Setup animations and visual effects
    document.querySelectorAll('.visual-element').forEach(el => el.classList.add('animate'));
    initObserver();
    handleParallaxCards();
    
    // Setup interactions
    setupThemeToggle();
    setupButtons();
    setupHeaderScroll();
    
    // Load content
    loadAttractions();
    
    // Logo click event
    document.querySelector('.logo').addEventListener('click', () => location.reload());
});

// Setup IntersectionObserver for animations
function initObserver() {
    const observer = new IntersectionObserver(
        entries => entries.forEach(entry => {
            if (entry.isIntersecting) entry.target.classList.add('visible');
        }), 
        { threshold: 0.1 }
    );
    
    document.querySelectorAll('.fade-in, .slide-up').forEach(el => observer.observe(el));
}

// Load and setup attraction cards
function loadAttractions() {
    const track = document.getElementById('attractionsTrack');
    
    // Shuffle and select attractions
    [...attractionsData]
        .sort(() => 0.5 - Math.random())
        .slice(0, 6)
        .forEach(item => {
            const card = document.createElement('div');
            card.className = 'attraction-card';
            
            // Use lazy loading for images
            card.innerHTML = `
                <div class="attraction-img" data-bg="${item.imageUrl}">
                    <div class="attraction-overlay">
                        <a href="${item.moreDetails}" class="attraction-link" target="_blank">View Details</a>
                    </div>
                </div>
                <div class="attraction-details">
                    <h3 class="attraction-name">${item.name}</h3>
                    <p class="attraction-location">${item.location}</p>
                </div>
            `;
            track.appendChild(card);
        });
        
    // Set up lazy loading for attraction images
    setupLazyLoading();
}

// Lazy load images for better performance
function setupLazyLoading() {
    const lazyImages = document.querySelectorAll('.attraction-img[data-bg]');
    
    const lazyLoadObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.style.backgroundImage = `url('${img.dataset.bg}')`;
                img.classList.add('loaded');
                lazyLoadObserver.unobserve(img);
            }
        });
    }, { rootMargin: '100px' });
    
    lazyImages.forEach(image => lazyLoadObserver.observe(image));
}

// Setup parallax effect on cards
function handleParallaxCards() {
    document.addEventListener('mousemove', e => {
        const cards = document.querySelectorAll('.attraction-card');
        cards.forEach(card => {
            const rect = card.getBoundingClientRect();
            if (e.clientX >= rect.left && e.clientX <= rect.right && 
                e.clientY >= rect.top && e.clientY <= rect.bottom) {
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const xOffset = ((x / rect.width) - 0.5) * 10;
                const yOffset = ((y / rect.height) - 0.5) * 10;
                
                card.style.transform = `perspective(1000px) rotateX(${-yOffset}deg) rotateY(${xOffset}deg) scale3d(1.02, 1.02, 1.02)`;
            }
        });
    });
    
    document.querySelectorAll('.attraction-card').forEach(card => {
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) scale3d(1, 1, 1)';
        });
    });
}

// Setup all buttons
function setupButtons() {
    // Find my vibe button
    document.getElementById('findBtn').addEventListener('click', () => {
        document.querySelector('.hero-content').classList.add('search-active');
        document.querySelector('.hero-visual').classList.add('search-active');
        
        setTimeout(() => {
            // Reset search form state when showing it again
            document.querySelector('.search-input').value = '';
            document.getElementById('searchForm').classList.add('active');
            
            // Delayed focus to ensure suggestions display properly
            setTimeout(() => {
                document.querySelector('.search-input').focus();
            }, 50);
        }, 400);
    });
    
    // CTA find button
    document.getElementById('ctaFindBtn').addEventListener('click', () => {
        document.querySelector('html, body').scrollTop = 0;
        setTimeout(() => document.getElementById('findBtn').click(), 800);
    });
    
    // Back button
    document.getElementById('backBtn').addEventListener('click', () => {
        document.getElementById('searchForm').classList.remove('active');
        
        setTimeout(() => {
            document.querySelector('.hero-content').classList.remove('search-active');
            document.querySelector('.hero-visual').classList.remove('search-active');
        }, 300);
    });
    
    // Explore button
    document.getElementById('exploreBtn').addEventListener('click', () => {
        const attractionsSection = document.getElementById('attractionsSection');
        const headerHeight = document.querySelector('.header').offsetHeight;
        
        window.scrollTo({
            top: attractionsSection.offsetTop - headerHeight - 20,
            behavior: 'smooth'
        });
    });
}

// Theme toggle functionality
function setupThemeToggle() {
    const darkToggle = document.getElementById('darkModeToggle');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)');
    const storedTheme = localStorage.getItem('theme');
    
    // Apply initial theme
    const initialTheme = storedTheme || (prefersDark.matches ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme', initialTheme);
    darkToggle.checked = initialTheme === 'dark';
    
    // Handle toggle
    darkToggle.addEventListener('change', () => {
        const theme = darkToggle.checked ? 'dark' : 'light';
        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem('theme', theme);
    });
    
    // System preference change
    prefersDark.addEventListener('change', e => {
        if (!localStorage.getItem('theme')) {
            const theme = e.matches ? 'dark' : 'light';
            document.documentElement.setAttribute('data-theme', theme);
            darkToggle.checked = e.matches;
        }
    });
}

// Header scroll behavior
function setupHeaderScroll() {
    const header = document.querySelector('.header');
    let lastScrollTop = 0;
    
    window.addEventListener('scroll', () => {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;
        
        if (scrollTop > 100) {
            header.classList.add('header-scrolled');
            header.classList.toggle('header-hidden', scrollTop > lastScrollTop);
        } else {
            header.classList.remove('header-scrolled', 'header-hidden');
        }
        
        lastScrollTop = scrollTop;
    });
}