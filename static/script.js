document.addEventListener('DOMContentLoaded', function() {
    loadStats();
    setupEventListeners();
    performDefaultSearch();
});

function setupEventListeners() {
    const searchBtn = document.getElementById('searchBtn');
    const minInput = document.getElementById('min');
    const maxInput = document.getElementById('max');

    searchBtn.addEventListener('click', performSearch);
    minInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });
    maxInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });

    // Modal close
    const modal = document.getElementById('imageModal');
    const closeBtn = document.querySelector('.close');
    closeBtn.addEventListener('click', () => {
        modal.style.display = 'none';
    });
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.style.display = 'none';
        }
    });
}

function loadStats() {
    fetch('/api/stats')
        .then(response => response.json())
        .then(data => {
            const statsText = `📊 Total Images: ${data.total_images} | Unique Numbers: ${data.total_unique_numbers} | Range: ${data.min_number}-${data.max_number}`;
            document.getElementById('stats').textContent = statsText;
        })
        .catch(error => console.error('Error loading stats:', error));
}

function performDefaultSearch() {
    const min = document.getElementById('min').value;
    const max = document.getElementById('max').value;
    filterImages(min, max);
}

function performSearch() {
    const min = document.getElementById('min').value;
    const max = document.getElementById('max').value;

    if (!min || !max) {
        alert('Please enter both minimum and maximum values');
        return;
    }

    if (parseInt(min) > parseInt(max)) {
        alert('Minimum value should be less than maximum value');
        return;
    }

    filterImages(min, max);
}

function filterImages(min, max) {
    const loading = document.getElementById('loading');
    const noResults = document.getElementById('noResults');
    const imageGrid = document.getElementById('imageGrid');

    loading.style.display = 'block';
    noResults.style.display = 'none';
    imageGrid.innerHTML = '';

    fetch('/api/filter', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            min: parseInt(min),
            max: parseInt(max)
        })
    })
    .then(response => response.json())
    .then(data => {
        loading.style.display = 'none';

        if (data.success) {
            const resultTitle = document.getElementById('resultTitle');
            resultTitle.textContent = `Found ${data.count} image${data.count !== 1 ? 's' : ''} with numbers between ${data.min}-${data.max}`;

            if (data.count === 0) {
                noResults.style.display = 'block';
            } else {
                displayImages(data.images);
            }
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        loading.style.display = 'none';
        console.error('Error:', error);
        alert('Error fetching results');
    });
}

function displayImages(images) {
    const imageGrid = document.getElementById('imageGrid');

    images.forEach(img => {
        const card = document.createElement('div');
        card.className = 'image-card';

        const imgElement = document.createElement('img');
        imgElement.src = img.url || `/images/${encodeURIComponent(img.filename)}`;
        imgElement.alt = img.filename;

        const infoDiv = document.createElement('div');
        infoDiv.className = 'image-card-info';

        const filenameP = document.createElement('p');
        filenameP.className = 'image-card-filename';
        filenameP.textContent = img.filename;

        const numbersP = document.createElement('p');
        numbersP.className = 'image-card-numbers';
        numbersP.innerHTML = `<strong>Matching:</strong> ${img.matching_numbers.map(n => `<span class="number-badge">${n}</span>`).join('')}`;

        infoDiv.appendChild(filenameP);
        infoDiv.appendChild(numbersP);

        card.appendChild(imgElement);
        card.appendChild(infoDiv);

        card.addEventListener('click', () => openModal(img));

        imageGrid.appendChild(card);
    });
}

function openModal(imageData) {
    const modal = document.getElementById('imageModal');
    const modalImage = document.getElementById('modalImage');
    const modalFileName = document.getElementById('modalFileName');
    const modalNumbers = document.getElementById('modalNumbers');

    modalImage.src = imageData.url || `/images/${encodeURIComponent(imageData.filename)}`;
    modalFileName.innerHTML = `<strong>File:</strong> ${imageData.filename}`;
    modalNumbers.innerHTML = `<strong>All Numbers in Image:</strong> ${imageData.all_numbers.join(', ')}`;

    modal.style.display = 'flex';
}
