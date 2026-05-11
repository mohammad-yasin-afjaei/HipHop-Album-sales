/**
 * RAP BAZAAR - PRESALE APP
 * Frontend JavaScript for form submission and payment flow
 */

// ============================================
// CSRF TOKEN HANDLING
// ============================================

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken') || document.querySelector('[name=csrfmiddlewaretoken]')?.value;

// ============================================
// FORM SUBMISSION
// ============================================

document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('presale-form');

    if (form) {
        form.addEventListener('submit', function (e) {
            e.preventDefault();
            submitForm();
        });
    }

    // Real-time validation
    const amountInput = document.getElementById('amount');
    if (amountInput) {
        amountInput.addEventListener('blur', function () {
            validateAmount();
        });
    }
});

function validateAmount() {
    const amountInput = document.getElementById('amount');
    const errorEl = document.getElementById('error-amount');
    const amount = parseInt(amountInput.value) || 0;

    if (amount < 500000) {
        errorEl.textContent = 'حداقل مبلغ ۵۰۰٬۰۰۰ تومان است.';
        errorEl.classList.add('show');
        return false;
    } else {
        errorEl.textContent = '';
        errorEl.classList.remove('show');
        return true;
    }
}

function submitForm() {
    // Clear previous errors
    clearAllErrors();

    // Get form data
    const fullName = document.getElementById('full_name').value.trim();
    const email = document.getElementById('email').value.trim();
    const amount = parseInt(document.getElementById('amount').value) || 0;

    // Validation
    let hasError = false;

    if (!fullName) {
        showError('full_name', 'نام اجباری است.');
        hasError = true;
    }

    if (!email) {
        showError('email', 'ایمیل اجباری است.');
        hasError = true;
    } else if (!isValidEmail(email)) {
        showError('email', 'ایمیل معتبر نیست.');
        hasError = true;
    }

    if (amount < 500000) {
        showError('amount', 'حداقل مبلغ ۵۰۰٬۰۰۰ تومان است.');
        hasError = true;
    }

    if (hasError) {
        return;
    }

    // Disable submit button
    const submitBtn = document.querySelector('.btn-submit');
    submitBtn.classList.add('loading');
    submitBtn.disabled = true;

    // Send to server
    const payload = {
        full_name: fullName,
        email: email,
        amount: amount
    };

    fetch('/api/orders/create/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken
        },
        body: JSON.stringify(payload)
    })
        .then(response => response.json())
        .then(data => {
            if (data.ok) {
                // Spray tag effect
                sprayTagEffect();

                // Show success modal
                showSuccessModal(`شماره سفارش: #${data.order_id}`);

                // Redirect after short delay
                setTimeout(() => {
                    window.location.href = data.payment_url;
                }, 2000);
            } else {
                showErrorModal(data.error || 'خطا در درخواست.');
                submitBtn.classList.remove('loading');
                submitBtn.disabled = false;
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showErrorModal('خطای اتصال. لطفا دوباره تلاش کنید.');
            submitBtn.classList.remove('loading');
            submitBtn.disabled = false;
        });
}

// ============================================
// VALIDATION UTILITIES
// ============================================

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function showError(fieldName, message) {
    const errorEl = document.getElementById(`error-${fieldName}`);
    if (errorEl) {
        errorEl.textContent = message;
        errorEl.classList.add('show');
    }
}

function clearAllErrors() {
    const errors = document.querySelectorAll('.form-error');
    errors.forEach(error => {
        error.textContent = '';
        error.classList.remove('show');
    });
}

// ============================================
// MODALS
// ============================================

function showSuccessModal(message) {
    const modal = document.getElementById('success-modal');
    const msgEl = document.getElementById('modal-message');
    msgEl.textContent = message || 'درخواست شما پذیرفته شد. در حال انتقال به درگاه پرداخت...';
    modal.classList.add('show');
}

function closeModal() {
    const modal = document.getElementById('success-modal');
    modal.classList.remove('show');
}

function showErrorModal(message) {
    const modal = document.getElementById('error-modal');
    const msgEl = document.getElementById('error-message');
    msgEl.textContent = message || 'خطایی رخ داده است.';
    modal.classList.add('show');
}

function closeErrorModal() {
    const modal = document.getElementById('error-modal');
    modal.classList.remove('show');
}

// Close modals on background click
document.addEventListener('click', function (e) {
    const successModal = document.getElementById('success-modal');
    const errorModal = document.getElementById('error-modal');

    if (e.target === successModal) {
        closeModal();
    }
    if (e.target === errorModal) {
        closeErrorModal();
    }
});

// ============================================
// SPRAY TAG EFFECT (Canvas Animation)
// ============================================

function sprayTagEffect() {
    const canvas = document.getElementById('spray-canvas');
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    // Color palette
    const colors = [
        '#ff0055',  // neon red
        '#bb00ff',  // neon purple
        '#00ff88',  // neon green
        '#ff00aa',  // pink
        '#00ffff'   // cyan
    ];

    // Spray paint effect - multiple points
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2;
    const numSprays = 15;

    for (let i = 0; i < numSprays; i++) {
        setTimeout(() => {
            const color = colors[Math.floor(Math.random() * colors.length)];
            const angle = (Math.PI * 2 * i) / numSprays;
            const distance = 100 + Math.random() * 200;

            const x = centerX + Math.cos(angle) * distance;
            const y = centerY + Math.sin(angle) * distance;

            spray(ctx, x, y, color);
        }, i * 50);
    }

    // Fade out and clear canvas after animation
    setTimeout(() => {
        ctx.fillStyle = 'rgba(0, 0, 0, 0.02)';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
    }, numSprays * 50 + 500);

    setTimeout(() => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    }, numSprays * 50 + 2000);
}

function spray(ctx, x, y, color) {
    const particleCount = 30 + Math.random() * 20;
    ctx.fillStyle = color;
    ctx.globalAlpha = 0.7;

    for (let i = 0; i < particleCount; i++) {
        const angle = Math.random() * Math.PI * 2;
        const distance = Math.random() * 50 + 10;
        const px = x + Math.cos(angle) * distance;
        const py = y + Math.sin(angle) * distance;
        const size = Math.random() * 3 + 1;

        ctx.fillRect(px, py, size, size);
    }

    ctx.globalAlpha = 1;

    // Add glow effect
    ctx.strokeStyle = color;
    ctx.lineWidth = 2;
    ctx.globalAlpha = 0.3;
    ctx.beginPath();
    ctx.arc(x, y, 30, 0, Math.PI * 2);
    ctx.stroke();
    ctx.globalAlpha = 1;
}

// ============================================
// PARALLAX & ANIMATIONS
// ============================================

window.addEventListener('scroll', function () {
    const hero = document.querySelector('.hero');
    if (hero) {
        const scrollY = window.scrollY;
        hero.style.backgroundPosition = `0% ${scrollY * 0.5}px`;
    }
});

// ============================================
// RESPONSIVE CANVAS
// ============================================

window.addEventListener('resize', function () {
    const canvas = document.getElementById('spray-canvas');
    if (canvas) {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
});

// ============================================
// GLITCH TEXT EFFECT (Optional Enhancement)
// ============================================

function initGlitchEffect() {
    const glitchElements = document.querySelectorAll('.glitch');

    glitchElements.forEach(element => {
        const text = element.textContent;

        element.addEventListener('mouseenter', function () {
            let glitchText = '';
            for (let i = 0; i < text.length; i++) {
                if (Math.random() > 0.5) {
                    glitchText += String.fromCharCode(Math.random() * 94 + 33);
                } else {
                    glitchText += text[i];
                }
            }
            element.textContent = glitchText;
        });

        element.addEventListener('mouseleave', function () {
            element.textContent = text;
        });
    });
}

// Initialize glitch effect
initGlitchEffect();

// ============================================
// NUMBER FORMATTING
// ============================================

function formatCurrency(value) {
    return new Intl.NumberFormat('fa-IR').format(value);
}

// Format amount display
const amountInput = document.getElementById('amount');
if (amountInput) {
    amountInput.addEventListener('input', function () {
        if (this.value) {
            const formatted = formatCurrency(parseInt(this.value));
            // Update placeholder or display formatted value
        }
    });
}

// ============================================
// ANALYTICS (Optional)
// ============================================

function trackEvent(eventName, data = {}) {
    console.log(`Event: ${eventName}`, data);
    // Add your analytics tracking here (Google Analytics, etc.)
}

// Track form interactions
document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('presale-form');
    if (form) {
        form.addEventListener('focus', function (e) {
            if (e.target.name) {
                trackEvent('form_field_focus', { field: e.target.name });
            }
        }, true);
    }
});

console.log('RAP BAZAAR - Presale app loaded successfully! 🎤🔥');
