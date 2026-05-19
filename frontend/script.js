// Highlighting current menu item in sidebar during scroll
window.addEventListener('scroll', () => {
    const sections = ['overview', 'dataset', 'preprocessing', 'models', 'chart', 'predictor', 'pipeline', 'conclusion'];
    let current = 'overview';
    
    sections.forEach(sec => {
        const element = document.getElementById(sec);
        if (element) {
            const rect = element.getBoundingClientRect();
            if (rect.top <= 150) {
                current = sec;
            }
        }
    });
    
    // Map section IDs to Menu IDs
    const menuMapping = {
        'overview': 'menu-overview',
        'dataset': 'menu-dataset',
        'preprocessing': 'menu-preprocessing',
        'models': 'menu-models',
        'chart': 'menu-chart',
        'predictor': 'menu-predictor',
        'pipeline': 'menu-pipeline',
        'conclusion': 'menu-conclusion'
    };
    
    document.querySelectorAll('.sidebar-menu-item').forEach(item => {
        item.classList.remove('active');
    });
    
    const activeItem = document.getElementById(menuMapping[current]);
    if (activeItem) {
        activeItem.classList.add('active');
    }
});

// Predict Rating using the Flask API endpoint
function predictRating() {
    const textInput = document.getElementById('reviewText');
    const text = textInput.value.trim();
    const scoreDisplay = document.getElementById('scoreDisplay');
    const starContainer = document.getElementById('starContainer');
    const verdictText = document.getElementById('verdictText');
    
    if (!text) {
        alert("Please write a short review text inside the input container first!");
        return;
    }
    
    scoreDisplay.textContent = "...";
    verdictText.textContent = "Querying Flask backend API for KNN model prediction...";
    
    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            review: text
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server error or model not loaded yet");
        }
        return response.json();
    })
    .then(data => {
        const score = data.rating;
        const verdict = data.verdict;
        
        // Update UI
        scoreDisplay.textContent = score;
        
        // Star renderer
        starContainer.innerHTML = '';
        for (let i = 1; i <= 5; i++) {
            const star = document.createElement('i');
            star.className = 'fa-solid fa-star';
            if (i <= score) {
                star.className += ' active';
                star.style.animationDelay = `${(i - 1) * 0.05}s`;
            }
            starContainer.appendChild(star);
        }
        
        verdictText.textContent = verdict;
    })
    .catch(error => {
        console.error("Error predicting rating:", error);
        scoreDisplay.textContent = "Error";
        verdictText.textContent = "Could not reach Flask API backend. Please ensure the backend server is running on localhost.";
    });
}
