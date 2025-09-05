/**
 * PM Internship Recommendation Engine
 * Main JavaScript File
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Language switcher
    setupLanguageSwitcher();
    
    // Profile completion progress
    updateProfileProgress();
    
    // Password strength meter
    setupPasswordStrengthMeter();
    
    // Form validations
    setupFormValidations();
    
    // Offline detection
    setupOfflineDetection();
    
    // Skill badges and interest badges
    setupSkillBadges();
    setupInterestBadges();
    
    // Notification system
    setupNotifications();
});

/**
 * Sets up the language switcher functionality
 */
function setupLanguageSwitcher() {
    const languageLinks = document.querySelectorAll('[data-language]');
    
    languageLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const language = this.getAttribute('data-language');
            
            // Save language preference to localStorage
            localStorage.setItem('preferredLanguage', language);
            
            // In a real app, this would load language resources
            // For this prototype, we'll just reload the page
            if (language !== 'en') {
                alert('Language changed to ' + (language === 'hi' ? 'Hindi' : language));
                // In a real implementation, this would update text content without reloading
            }
        });
    });
    
    // Load preferred language on page load
    const preferredLanguage = localStorage.getItem('preferredLanguage') || 'en';
    loadLanguageResources(preferredLanguage);
}

/**
 * Loads language resources based on the selected language
 * @param {string} lang - The language code (e.g., 'en', 'hi')
 */
function loadLanguageResources(lang) {
    // In a real app, this would load language resources from a JSON file
    console.log(`Loading language resources for: ${lang}`);
    
    // This is a placeholder for actual implementation
    // In a real app, this would fetch language JSON and update UI elements
}

/**
 * Updates the profile completion progress bar
 */
function updateProfileProgress() {
    const progressBar = document.querySelector('.profile-completion .progress-bar');
    
    if (progressBar) {
        const completedFields = document.querySelectorAll('.profile-checklist .text-success').length;
        const totalFields = document.querySelectorAll('.profile-checklist .fas').length;
        const completionPercentage = (completedFields / totalFields) * 100;
        
        progressBar.style.width = `${completionPercentage}%`;
        progressBar.setAttribute('aria-valuenow', completionPercentage);
        
        const completionText = document.querySelector('.profile-completion .completion-text');
        if (completionText) {
            completionText.textContent = `${Math.round(completionPercentage)}% Complete`;
        }
    }
}

/**
 * Sets up the password strength meter functionality
 */
function setupPasswordStrengthMeter() {
    const passwordInput = document.getElementById('password');
    const progressBar = document.querySelector('.password-strength .progress-bar');
    
    if (passwordInput && progressBar) {
        passwordInput.addEventListener('input', function() {
            const password = this.value;
            let strength = 0;
            
            // Length check
            if (password.length >= 8) {
                strength += 25;
            }
            
            // Contains lowercase
            if (/[a-z]/.test(password)) {
                strength += 25;
            }
            
            // Contains uppercase
            if (/[A-Z]/.test(password)) {
                strength += 25;
            }
            
            // Contains number or special char
            if (/[0-9!@#$%^&*(),.?":{}|<>]/.test(password)) {
                strength += 25;
            }
            
            // Update progress bar
            progressBar.style.width = strength + '%';
            
            // Update color based on strength
            if (strength < 50) {
                progressBar.className = 'progress-bar bg-danger';
            } else if (strength < 75) {
                progressBar.className = 'progress-bar bg-warning';
            } else {
                progressBar.className = 'progress-bar bg-success';
            }
        });
    }
}

/**
 * Sets up form validations
 */
function setupFormValidations() {
    const forms = document.querySelectorAll('.needs-validation');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            form.classList.add('was-validated');
        });
    });
    
    // Password confirmation validation
    const passwordConfirmation = document.getElementById('confirm_password');
    if (passwordConfirmation) {
        passwordConfirmation.addEventListener('input', function() {
            const password = document.getElementById('password').value;
            const confirmPassword = this.value;
            const feedback = document.getElementById('password-match-feedback');
            
            if (confirmPassword === '') {
                this.setCustomValidity('');
                if (feedback) {
                    feedback.textContent = '';
                    feedback.className = 'form-text';
                }
            } else if (password === confirmPassword) {
                this.setCustomValidity('');
                if (feedback) {
                    feedback.textContent = 'Passwords match';
                    feedback.className = 'form-text text-success';
                }
            } else {
                this.setCustomValidity('Passwords do not match');
                if (feedback) {
                    feedback.textContent = 'Passwords do not match';
                    feedback.className = 'form-text text-danger';
                }
            }
        });
    }
}

/**
 * Sets up offline detection
 */
function setupOfflineDetection() {
    window.addEventListener('online', updateOnlineStatus);
    window.addEventListener('offline', updateOnlineStatus);
    
    function updateOnlineStatus(event) {
        const condition = navigator.onLine ? 'online' : 'offline';
        
        if (condition === 'offline') {
            showOfflineNotification();
        } else {
            hideOfflineNotification();
        }
    }
    
    function showOfflineNotification() {
        // Check if notification already exists
        if (document.getElementById('offline-notification')) {
            return;
        }
        
        const notification = document.createElement('div');
        notification.id = 'offline-notification';
        notification.className = 'offline-notification';
        notification.innerHTML = `
            <div class="offline-content">
                <i class="fas fa-wifi-slash"></i>
                <span>You are currently offline. Some features may be limited.</span>
            </div>
        `;
        
        document.body.appendChild(notification);
        
        // Add styles if not already in CSS
        const style = document.createElement('style');
        style.textContent = `
            .offline-notification {
                position: fixed;
                bottom: 20px;
                left: 20px;
                background-color: #333;
                color: white;
                padding: 10px 15px;
                border-radius: 5px;
                z-index: 9999;
                display: flex;
                align-items: center;
                box-shadow: 0 2px 10px rgba(0,0,0,0.2);
            }
            .offline-content {
                display: flex;
                align-items: center;
            }
            .offline-content i {
                margin-right: 10px;
            }
        `;
        document.head.appendChild(style);
    }
    
    function hideOfflineNotification() {
        const notification = document.getElementById('offline-notification');
        if (notification) {
            notification.remove();
        }
    }
}

/**
 * Sets up skill badges functionality
 */
function setupSkillBadges() {
    const skillBadges = document.querySelectorAll('.skill-badge');
    const skillsInput = document.getElementById('skills');
    
    if (skillBadges.length > 0 && skillsInput) {
        skillBadges.forEach(badge => {
            badge.addEventListener('click', function() {
                const skill = this.getAttribute('data-skill');
                let currentSkills = skillsInput.value ? skillsInput.value.split(',').map(s => s.trim()) : [];
                
                if (currentSkills.includes(skill)) {
                    // Remove skill
                    currentSkills = currentSkills.filter(s => s !== skill);
                    this.classList.remove('selected');
                } else {
                    // Add skill
                    currentSkills.push(skill);
                    this.classList.add('selected');
                }
                
                skillsInput.value = currentSkills.join(', ');
            });
            
            // Pre-select badges based on current skills
            if (skillsInput.value && skillsInput.value.includes(badge.getAttribute('data-skill'))) {
                badge.classList.add('selected');
            }
        });
    }
}

/**
 * Sets up interest badges functionality
 */
function setupInterestBadges() {
    const interestBadges = document.querySelectorAll('.interest-badge');
    const interestsInput = document.getElementById('interests');
    
    if (interestBadges.length > 0 && interestsInput) {
        interestBadges.forEach(badge => {
            badge.addEventListener('click', function() {
                const interest = this.getAttribute('data-interest');
                let currentInterests = interestsInput.value ? interestsInput.value.split(',').map(i => i.trim()) : [];
                
                if (currentInterests.includes(interest)) {
                    // Remove interest
                    currentInterests = currentInterests.filter(i => i !== interest);
                    this.classList.remove('selected');
                } else {
                    // Add interest
                    currentInterests.push(interest);
                    this.classList.add('selected');
                }
                
                interestsInput.value = currentInterests.join(', ');
            });
            
            // Pre-select badges based on current interests
            if (interestsInput.value && interestsInput.value.includes(badge.getAttribute('data-interest'))) {
                badge.classList.add('selected');
            }
        });
    }
}

/**
 * Sets up the notification system
 */
function setupNotifications() {
    // Check for notification permission
    if ('Notification' in window) {
        if (Notification.permission !== 'granted' && Notification.permission !== 'denied') {
            // Create a button to request permission
            const notificationBtn = document.createElement('button');
            notificationBtn.id = 'notification-permission-btn';
            notificationBtn.className = 'btn btn-sm btn-primary notification-btn';
            notificationBtn.innerHTML = '<i class="fas fa-bell me-1"></i> Enable Notifications';
            notificationBtn.style.position = 'fixed';
            notificationBtn.style.bottom = '20px';
            notificationBtn.style.right = '20px';
            notificationBtn.style.zIndex = '9999';
            
            notificationBtn.addEventListener('click', function() {
                requestNotificationPermission();
                this.remove();
            });
            
            document.body.appendChild(notificationBtn);
        }
    }
}

/**
 * Requests notification permission
 */
function requestNotificationPermission() {
    if ('Notification' in window) {
        Notification.requestPermission().then(function(permission) {
            if (permission === 'granted') {
                // Show a welcome notification
                const notification = new Notification('Notifications Enabled', {
                    body: 'You will now receive updates about your internship applications.',
                    icon: '/static/images/logo.png'
                });
                
                // Save preference to localStorage
                localStorage.setItem('notificationsEnabled', 'true');
            }
        });
    }
}

/**
 * Shows a notification
 * @param {string} title - The notification title
 * @param {string} message - The notification message
 * @param {string} icon - The notification icon path
 */
function showNotification(title, message, icon = '/static/images/logo.png') {
    if ('Notification' in window && Notification.permission === 'granted') {
        const notification = new Notification(title, {
            body: message,
            icon: icon
        });
        
        notification.onclick = function() {
            window.focus();
            this.close();
        };
    }
}

/**
 * Service Worker Registration
 */
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/static/js/service-worker.js')
            .then(registration => {
                console.log('Service Worker registered with scope:', registration.scope);
            })
            .catch(error => {
                console.error('Service Worker registration failed:', error);
            });
    });
}

/**
 * Copy to clipboard functionality
 * @param {string} text - The text to copy
 * @param {HTMLElement} button - The button element that triggered the copy
 */
function copyToClipboard(text, button) {
    navigator.clipboard.writeText(text).then(function() {
        const originalText = button.textContent;
        button.textContent = 'Copied!';
        
        setTimeout(function() {
            button.textContent = originalText;
        }, 2000);
    }).catch(function(err) {
        console.error('Could not copy text: ', err);
    });
}

/**
 * Toggles password visibility
 * @param {string} inputId - The ID of the password input field
 * @param {HTMLElement} button - The button element that toggles visibility
 */
function togglePasswordVisibility(inputId, button) {
    const passwordInput = document.getElementById(inputId);
    const icon = button.querySelector('i');
    
    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        icon.classList.remove('fa-eye');
        icon.classList.add('fa-eye-slash');
    } else {
        passwordInput.type = 'password';
        icon.classList.remove('fa-eye-slash');
        icon.classList.add('fa-eye');
    }
}

/**
 * Filters internship listings based on search criteria
 */
function filterInternships() {
    const searchQuery = document.getElementById('searchQuery')?.value.toLowerCase() || '';
    const locationFilter = document.getElementById('locationFilter')?.value.toLowerCase() || '';
    const sectorFilter = document.getElementById('sectorFilter')?.value.toLowerCase() || '';
    const durationFilter = document.getElementById('durationFilter')?.value || '';
    const stipendFilter = document.getElementById('stipendFilter')?.value || '';
    const postedDateFilter = document.getElementById('postedDateFilter')?.value || '';
    const sortOrder = document.getElementById('sortOrder')?.value || 'newest';
    
    const internshipCards = document.querySelectorAll('.internship-card');
    let visibleCount = 0;
    
    internshipCards.forEach(card => {
        const title = card.querySelector('h5')?.textContent.toLowerCase() || '';
        const company = card.querySelector('p')?.textContent.toLowerCase() || '';
        const cardLocation = card.querySelector('.badge:nth-of-type(1)')?.textContent.toLowerCase() || '';
        const cardSector = card.querySelector('.badge:nth-of-type(4)')?.textContent.toLowerCase() || '';
        const description = card.querySelector('.internship-description')?.textContent.toLowerCase() || '';
        
        // Check if the card matches all filters
        const matchesQuery = searchQuery === '' || 
            title.includes(searchQuery) || 
            company.includes(searchQuery) || 
            description.includes(searchQuery);
        
        const matchesLocation = locationFilter === '' || cardLocation.includes(locationFilter);
        const matchesSector = sectorFilter === '' || cardSector.includes(sectorFilter);
        
        // For simplicity, we're not implementing all filters in this prototype
        // In a real app, you would check all filters
        
        if (matchesQuery && matchesLocation && matchesSector) {
            card.style.display = 'block';
            visibleCount++;
        } else {
            card.style.display = 'none';
        }
    });
    
    // Update result count
    const resultCount = document.getElementById('resultCount');
    if (resultCount) {
        resultCount.textContent = visibleCount;
    }
    
    // Show no results message if needed
    const internshipsList = document.getElementById('internshipsList');
    if (internshipsList) {
        if (visibleCount === 0) {
            if (!document.querySelector('.no-results-message')) {
                const noResults = document.createElement('div');
                noResults.className = 'text-center py-5 no-results-message';
                noResults.innerHTML = `
                    <img src="/static/images/no-results.png" alt="No Results" class="img-fluid mb-3" style="max-height: 200px;">
                    <h4 class="fw-bold">No internships found</h4>
                    <p class="text-muted">Try adjusting your filters or search terms</p>
                `;
                internshipsList.appendChild(noResults);
            }
        } else {
            const noResults = document.querySelector('.no-results-message');
            if (noResults) {
                noResults.remove();
            }
        }
    }
}

/**
 * Toggles saving an internship
 * @param {HTMLElement} button - The button element that toggles saving
 */
function toggleSaveInternship(button) {
    const icon = button.querySelector('i');
    
    if (icon.classList.contains('far')) {
        icon.classList.remove('far');
        icon.classList.add('fas');
        button.innerHTML = '<i class="fas fa-bookmark me-2"></i> Saved';
        
        // Save to localStorage
        const internshipId = button.getAttribute('data-internship-id');
        if (internshipId) {
            const savedInternships = JSON.parse(localStorage.getItem('savedInternships') || '[]');
            if (!savedInternships.includes(internshipId)) {
                savedInternships.push(internshipId);
                localStorage.setItem('savedInternships', JSON.stringify(savedInternships));
            }
        }
    } else {
        icon.classList.remove('fas');
        icon.classList.add('far');
        button.innerHTML = '<i class="far fa-bookmark me-2"></i> Save';
        
        // Remove from localStorage
        const internshipId = button.getAttribute('data-internship-id');
        if (internshipId) {
            const savedInternships = JSON.parse(localStorage.getItem('savedInternships') || '[]');
            const updatedSavedInternships = savedInternships.filter(id => id !== internshipId);
            localStorage.setItem('savedInternships', JSON.stringify(updatedSavedInternships));
        }
    }
}

/**
 * Initializes charts on the dashboard
 */
function initDashboardCharts() {
    // Application Status Chart
    const statusCtx = document.getElementById('applicationStatusChart');
    
    if (statusCtx) {
        // Get data from data attributes
        const appliedCount = parseInt(statusCtx.getAttribute('data-applied') || 0);
        const reviewingCount = parseInt(statusCtx.getAttribute('data-reviewing') || 0);
        const acceptedCount = parseInt(statusCtx.getAttribute('data-accepted') || 0);
        const rejectedCount = parseInt(statusCtx.getAttribute('data-rejected') || 0);
        
        const statusChart = new Chart(statusCtx, {
            type: 'doughnut',
            data: {
                labels: ['Applied', 'Reviewing', 'Accepted', 'Rejected'],
                datasets: [{
                    data: [appliedCount, reviewingCount, acceptedCount, rejectedCount],
                    backgroundColor: [
                        '#4285F4',  // Blue for Applied
                        '#FBBC05',  // Yellow for Reviewing
                        '#34A853',  // Green for Accepted
                        '#EA4335'   // Red for Rejected
                    ],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '70%',
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            usePointStyle: true,
                            padding: 20
                        }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const label = context.label || '';
                                const value = context.raw || 0;
                                const total = context.dataset.data.reduce((acc, data) => acc + data, 0);
                                const percentage = Math.round((value / total) * 100);
                                return `${label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });
    }
}