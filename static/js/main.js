// main.js - JavaScript pour l'interactivité de l'application de rendement agricole

document.addEventListener('DOMContentLoaded', function() {
    // Initialisation
    initializeSliders();
    setupFormValidation();
    setupAnimations();
    
    console.log('Application de prédiction du rendement agricole initialisée');
});

/**
 * Configure les sliders pour synchroniser avec les inputs numériques
 */
function initializeSliders() {
    // Humidité du Sol
    const humSolInput = document.getElementById('humidite_sol');
    const humSolSlider = document.getElementById('humSolSlider');
    const humSolValue = document.getElementById('humSolValue');
    
    if (humSolInput && humSolSlider && humSolValue) {
        syncInputWithSlider(humSolInput, humSolSlider, humSolValue, '%');
    }
    
    // Température
    const tempInput = document.getElementById('temperature');
    const tempSlider = document.getElementById('tempSlider');
    const tempValue = document.getElementById('tempValue');
    
    if (tempInput && tempSlider && tempValue) {
        syncInputWithSlider(tempInput, tempSlider, tempValue, '°C');
    }
    
    // Précipitations
    const precipInput = document.getElementById('precipitations');
    const precipSlider = document.getElementById('precipSlider');
    const precipValue = document.getElementById('precipValue');
    
    if (precipInput && precipSlider && precipValue) {
        syncInputWithSlider(precipInput, precipSlider, precipValue, ' mm');
    }
    
    // Qualité du Sol
    const qualSolInput = document.getElementById('qualite_sol');
    const qualSolSlider = document.getElementById('qualSolSlider');
    const qualSolValue = document.getElementById('qualSolValue');
    
    if (qualSolInput && qualSolSlider && qualSolValue) {
        syncInputWithSlider(qualSolInput, qualSolSlider, qualSolValue, '');
    }
}

/**
 * Synchronise un input numérique avec son slider
 * @param {HTMLElement} input - Input numérique
 * @param {HTMLElement} slider - Slider range
 * @param {HTMLElement} display - Élément d'affichage de la valeur
 * @param {string} unit - Unité à afficher
 */
function syncInputWithSlider(input, slider, display, unit) {
    // Mettre à jour le display initial
    updateDisplay(input.value, display, unit);
    
    // Quand le slider change, mettre à jour l'input
    slider.addEventListener('input', function() {
        input.value = this.value;
        updateDisplay(this.value, display, unit);
        validateInput(input);
    });
    
    // Quand l'input change, mettre à jour le slider
    input.addEventListener('input', function() {
        const value = parseFloat(this.value);
        const min = parseFloat(this.min);
        const max = parseFloat(this.max);
        
        if (!isNaN(value) && value >= min && value <= max) {
            slider.value = value;
            updateDisplay(value, display, unit);
        }
        validateInput(this);
    });
    
    // Validation au blur
    input.addEventListener('blur', function() {
        enforceMinMax(this, slider, display, unit);
    });
}

/**
 * Met à jour l'affichage de la valeur
 * @param {number|string} value - Valeur à afficher
 * @param {HTMLElement} display - Élément d'affichage
 * @param {string} unit - Unité
 */
function updateDisplay(value, display, unit) {
    const numValue = parseFloat(value);
    if (!isNaN(numValue)) {
        display.textContent = `${numValue}${unit}`;
        
        // Animation de changement
        display.classList.add('value-change');
        setTimeout(() => display.classList.remove('value-change'), 200);
    }
}

/**
 * Force la valeur à rester dans les limites min/max
 * @param {HTMLElement} input - Input à valider
 * @param {HTMLElement} slider - Slider associé
 * @param {HTMLElement} display - Display associé
 * @param {string} unit - Unité
 */
function enforceMinMax(input, slider, display, unit) {
    let value = parseFloat(input.value);
    const min = parseFloat(input.min);
    const max = parseFloat(input.max);
    
    if (isNaN(value)) {
        value = min;
    } else if (value < min) {
        value = min;
    } else if (value > max) {
        value = max;
    }
    
    input.value = value;
    slider.value = value;
    updateDisplay(value, display, unit);
}

/**
 * Valide un input en temps réel
 * @param {HTMLElement} input - Input à valider
 */
function validateInput(input) {
    const value = parseFloat(input.value);
    const min = parseFloat(input.min);
    const max = parseFloat(input.max);
    
    if (isNaN(value) || value < min || value > max) {
        input.style.borderColor = '#ef4444';
    } else {
        input.style.borderColor = '#334155';
    }
}

/**
 * Configure la validation du formulaire
 */
function setupFormValidation() {
    const form = document.getElementById('predictionForm');
    
    if (!form) return;
    
    form.addEventListener('submit', function(e) {
        // Validation avant soumission
        const inputs = form.querySelectorAll('input[type="number"]');
        let isValid = true;
        
        inputs.forEach(input => {
            const value = parseFloat(input.value);
            const min = parseFloat(input.min);
            const max = parseFloat(input.max);
            
            if (isNaN(value) || value < min || value > max) {
                isValid = false;
                input.style.borderColor = '#ef4444';
                
                // Afficher un message d'erreur
                showError(input, `Valeur invalide. Doit être entre ${min} et ${max}.`);
            }
        });
        
        if (!isValid) {
            e.preventDefault();
            showNotification('Veuillez corriger les valeurs invalides.', 'error');
        } else {
            // Animation de chargement
            showLoadingState(form);
        }
    });
}

/**
 * Affiche un message d'erreur pour un input
 * @param {HTMLElement} input - Input avec erreur
 * @param {string} message - Message d'erreur
 */
function showError(input, message) {
    // Supprimer les messages d'erreur existants
    const existingError = input.parentElement.querySelector('.error-message');
    if (existingError) {
        existingError.remove();
    }
    
    // Créer et afficher le nouveau message
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.textContent = message;
    errorDiv.style.color = '#ef4444';
    errorDiv.style.fontSize = '0.85rem';
    errorDiv.style.marginTop = '5px';
    
    input.parentElement.appendChild(errorDiv);
    
    // Supprimer après 3 secondes
    setTimeout(() => errorDiv.remove(), 3000);
}

/**
 * Affiche une notification
 * @param {string} message - Message à afficher
 * @param {string} type - Type de notification (success, error, info)
 */
function showNotification(message, type = 'info') {
    // Créer la notification
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // Styles
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '15px 25px',
        borderRadius: '10px',
        boxShadow: '0 4px 15px rgba(0, 0, 0, 0.3)',
        zIndex: '10000',
        animation: 'slideInRight 0.3s ease-out',
        maxWidth: '400px',
        fontWeight: '500'
    });
    
    // Couleurs selon le type
    if (type === 'error') {
        notification.style.background = '#ef4444';
        notification.style.color = 'white';
    } else if (type === 'success') {
        notification.style.background = '#10b981';
        notification.style.color = 'white';
    } else {
        notification.style.background = '#0ea5e9';
        notification.style.color = 'white';
    }
    
    document.body.appendChild(notification);
    
    // Supprimer après 4 secondes
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 4000);
}

/**
 * Affiche l'état de chargement pendant la soumission
 * @param {HTMLElement} form - Formulaire
 */
function showLoadingState(form) {
    const button = form.querySelector('.btn-predict');
    if (button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Calcul en cours...';
        button.disabled = true;
        
        // Restaurer après 500ms (le temps que la page se recharge)
        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 500);
    }
}

/**
 * Configure les animations au scroll
 */
function setupAnimations() {
    // Observer pour les animations au scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Observer tous les cards
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });
}

/**
 * Utilitaire pour formater les nombres
 * @param {number} value - Valeur à formater
 * @param {number} decimals - Nombre de décimales
 * @returns {string} - Valeur formatée
 */
function formatNumber(value, decimals = 1) {
    return parseFloat(value).toFixed(decimals);
}

/**
 * Utilitaire pour copier les résultats dans le presse-papiers
 */
function copyResultsToClipboard() {
    const predictionValue = document.querySelector('.value-number');
    const predictionCategory = document.querySelector('.prediction-category span');
    const justification = document.querySelector('.justification p');
    
    if (predictionValue && predictionCategory && justification) {
        const text = `
Prédiction du Rendement Agricole
================================
Rendement: ${predictionValue.textContent}
Niveau: ${predictionCategory.textContent}

Analyse:
${justification.textContent}
        `.trim();
        
        navigator.clipboard.writeText(text).then(() => {
            showNotification('Résultats copiés dans le presse-papiers!', 'success');
        }).catch(err => {
            console.error('Erreur lors de la copie:', err);
            showNotification('Erreur lors de la copie.', 'error');
        });
    }
}

// Ajouter les styles pour les animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .value-change {
        animation: pulse 0.3s ease;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    /* Sliders colorés selon le type */
    .slider-water::-webkit-slider-thumb {
        background: linear-gradient(135deg, #0ea5e9 0%, #38bdf8 100%);
    }
    
    .slider-temp::-webkit-slider-thumb {
        background: linear-gradient(135deg, #f59e0b 0%, #fbbf24 100%);
    }
    
    .slider-rain::-webkit-slider-thumb {
        background: linear-gradient(135deg, #6366f1 0%, #818cf8 100%);
    }
    
    .slider-soil::-webkit-slider-thumb {
        background: linear-gradient(135deg, #84cc16 0%, #a3e635 100%);
    }
`;
document.head.appendChild(style);
