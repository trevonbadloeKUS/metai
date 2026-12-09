document.addEventListener('DOMContentLoaded', function () {
    // only the home page has these carousels
    if (!document.getElementById('data') || !document.querySelector('.swiper-container-1') || typeof Swiper === 'undefined') return;
    // First Carousel for Recent Publications
    var swiper1 = new Swiper('.swiper-container-1', {
        slidesPerView: 1,
        spaceBetween: 10,
        autoplay: {
            delay: 4000,
        },
        pagination: {
            el: '.swiper-pagination-1',
            clickable: true,
        },
        loop: true,
    });

    // Get the publication data from the script tag
    var data = JSON.parse(document.getElementById('data').textContent);

    // Sort publications by date in descending order
    data.sort((a, b) => new Date(b.date) - new Date(a.date));

    // Get the 3 most recent publications
    const publications = data.slice(0, 3);

    // Populate Swiper slides for the first carousel
    const swiperWrapper1 = document.querySelector('.swiper-wrapper-1');

    publications.forEach((pub, index) => {
        // Create Swiper slide
        const slide = document.createElement('div');
        slide.classList.add('swiper-slide');
        const img = document.createElement('img');
        img.alt = pub.title;
        // journal-name card if the paper's image link fails (see fallback.js)
        img.dataset.fallbackLabel = pub.publisher || '';
        img.dataset.fallbackYear = (pub.date || '').slice(0, 4);
        img.dataset.fallback = '/images/fallback.svg';
        img.onerror = () => (window.metaiFallback ? window.metaiFallback(img) : (img.src = img.dataset.fallback));
        img.referrerPolicy = 'no-referrer';
        img.src = pub.image || '';
        img.style.width = '100%';
        img.style.height = '100%';
        img.style.objectFit = 'contain';
        slide.appendChild(img);

        // Attach the index to the slide
        slide.dataset.pubIndex = index;

        swiperWrapper1.appendChild(slide);
    });

    // Set initial text for the first slide
    const publicationText = document.getElementById('publication-text');
    updatePublicationText(publications[0]);

    // Update text on slide change for the first carousel
    swiper1.on('slideChange', function () {
        const index = swiper1.slides[swiper1.realIndex].dataset.pubIndex;
        updatePublicationText(publications[index]);
    });

    function updatePublicationText(pub) {
        let highlight = pub.highlight ? `<p>${pub.highlight}</p>` : ''; // Check if highlight exists
        publicationText.innerHTML = `<h6><a href="${pub.link}" target="_blank">${pub.title}</a></h6>${highlight}`;
    }

    // Second Carousel for "What do we do?" section
    var swiper2 = new Swiper('.swiper-container-2', {
        slidesPerView: 1,
        spaceBetween: 10,
        autoplay: {
            delay: 4000,
        },
        pagination: {
            el: '.swiper-pagination-2',
            clickable: true,
        },
        loop: true,
    });

    // Define custom text for each slide in the second carousel
    const customSlides = [
        {
            title: "Metaphotonics",
            description: "Pushing the boundaries of light with optical metamaterials - engineered with nature-defying properties",
            link: "https://trevonbadloekus.github.io/metai/research/",
        },
        {
            title: "AI for Metaphotonics",
            description: "Applying state-of-the-art AI techniques for the inverse design and enhancement of metaphotonic systems",
            link: "https://trevonbadloekus.github.io/metai/research/",
        },
        {
            title: "Metaphotonics for AI",
            description: "Boosting the potential of AI with metaphotonics for optical computing",
            link: "https://trevonbadloekus.github.io/metai/research/",
        },
    ];

    // Set initial text for the first slide in the second carousel
    const customText = document.getElementById('custom-text');
    updateCustomText(0);

    // Update text on slide change for the second carousel
    swiper2.on('slideChange', function () {
        updateCustomText(swiper2.realIndex);
    });

    function updateCustomText(index) {
        const slideData = customSlides[index];
        customText.innerHTML = `<h6><a href="${slideData.link}">${slideData.title}</a></h6><p class="p.main">${slideData.description}</p>`;
    }

    // Initialize Swiper for News & Events
    var swiperNews = new Swiper('.swiper-container-news', {
        slidesPerView: 1,
        spaceBetween: 10,
        autoplay: {
            delay: 4000, // 4 seconds
        },
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        loop: true,
    });

    // Get the news data from the script tag
    var newsData = JSON.parse(document.getElementById('news-data').textContent);

    // Get the 3 most recent posts
    const recentNews = newsData.slice(0, 3);

    // Populate Swiper slides for News & Events
    const swiperWrapperNews = document.querySelector('.swiper-wrapper-news');

    recentNews.forEach(news => {
        // Create Swiper slide
        const slide = document.createElement('div');
        slide.classList.add('swiper-slide');
        const img = document.createElement('img');
        img.alt = news.title;
        img.dataset.fallback = '/images/fallback.svg';
        img.onerror = () => { img.onerror = null; img.src = img.dataset.fallback; };
        img.src = news.image || '';
        img.style.width = '100%'; // Ensure the image fits the container
        img.style.height = '100%'; // Maintain aspect ratio
        img.style.objectFit = 'contain';
        slide.appendChild(img);
        swiperWrapperNews.appendChild(slide);

        // Update news text
        const textDiv = document.createElement('div');
        textDiv.innerHTML = `<ul class="main-list"><li><p class="p.main"><a href="${news.link}">${news.title}</a></p></li></ul>`;
        document.getElementById('news-text').appendChild(textDiv);
    });

    // Update Swiper instance after adding slides
    swiperNews.update();
});
