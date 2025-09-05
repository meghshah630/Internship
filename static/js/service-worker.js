/**
 * PM Internship Recommendation Engine
 * Service Worker for PWA functionality
 */

const CACHE_NAME = 'pm-internship-v1';
const ASSETS_TO_CACHE = [
    '/',
    '/static/css/style.css',
    '/static/js/main.js',
    '/static/images/logo.png',
    '/static/images/favicon.ico',
    '/static/images/hero-image.png',
    '/static/images/benefits-image.png',
    '/static/images/no-results.png',
    '/static/images/no-applications.png',
    '/static/images/complete-profile.png',
    '/static/manifest.json',
    'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css',
    'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js',
    'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css',
    'https://cdn.jsdelivr.net/npm/chart.js',
    'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap'
];

// Install event - cache assets
self.addEventListener('install', event => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(cache => {
                console.log('Caching app assets');
                return cache.addAll(ASSETS_TO_CACHE);
            })
            .then(() => self.skipWaiting())
    );
});

// Activate event - clean up old caches
self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames.map(cacheName => {
                    if (cacheName !== CACHE_NAME) {
                        console.log('Deleting old cache:', cacheName);
                        return caches.delete(cacheName);
                    }
                })
            );
        }).then(() => self.clients.claim())
    );
});

// Fetch event - serve from cache, fall back to network
self.addEventListener('fetch', event => {
    // Skip cross-origin requests
    if (!event.request.url.startsWith(self.location.origin)) {
        return;
    }
    
    // Skip non-GET requests
    if (event.request.method !== 'GET') {
        return;
    }
    
    // For HTML requests - network first, then cache
    if (event.request.headers.get('accept').includes('text/html')) {
        event.respondWith(
            fetch(event.request)
                .then(response => {
                    // Clone the response
                    const responseToCache = response.clone();
                    
                    // Cache the response
                    caches.open(CACHE_NAME)
                        .then(cache => {
                            cache.put(event.request, responseToCache);
                        });
                    
                    return response;
                })
                .catch(() => {
                    // If network fails, try to serve from cache
                    return caches.match(event.request)
                        .then(cachedResponse => {
                            if (cachedResponse) {
                                return cachedResponse;
                            }
                            
                            // If not in cache, serve the offline page
                            return caches.match('/offline.html');
                        });
                })
        );
        return;
    }
    
    // For other requests - cache first, then network
    event.respondWith(
        caches.match(event.request)
            .then(cachedResponse => {
                if (cachedResponse) {
                    return cachedResponse;
                }
                
                // If not in cache, fetch from network
                return fetch(event.request)
                    .then(response => {
                        // Don't cache if not a valid response
                        if (!response || response.status !== 200 || response.type !== 'basic') {
                            return response;
                        }
                        
                        // Clone the response
                        const responseToCache = response.clone();
                        
                        // Cache the response
                        caches.open(CACHE_NAME)
                            .then(cache => {
                                cache.put(event.request, responseToCache);
                            });
                        
                        return response;
                    })
                    .catch(error => {
                        console.error('Fetch failed:', error);
                        
                        // For API requests, return a custom response
                        if (event.request.url.includes('/api/')) {
                            return new Response(
                                JSON.stringify({
                                    error: 'You are offline',
                                    message: 'Please check your internet connection'
                                }),
                                {
                                    headers: { 'Content-Type': 'application/json' }
                                }
                            );
                        }
                    });
            })
    );
});

// Background sync for offline form submissions
self.addEventListener('sync', event => {
    if (event.tag === 'sync-applications') {
        event.waitUntil(syncApplications());
    } else if (event.tag === 'sync-profile-updates') {
        event.waitUntil(syncProfileUpdates());
    }
});

// Push notifications
self.addEventListener('push', event => {
    const data = event.data.json();
    
    const options = {
        body: data.body,
        icon: '/static/images/logo.png',
        badge: '/static/images/badge.png',
        data: {
            url: data.url || '/'
        }
    };
    
    event.waitUntil(
        self.registration.showNotification(data.title, options)
    );
});

// Notification click event
self.addEventListener('notificationclick', event => {
    event.notification.close();
    
    event.waitUntil(
        clients.openWindow(event.notification.data.url)
    );
});

/**
 * Syncs pending applications when back online
 */
async function syncApplications() {
    try {
        // Get pending applications from IndexedDB
        const pendingApplications = await getPendingApplications();
        
        // Submit each pending application
        const promises = pendingApplications.map(async application => {
            try {
                const response = await fetch('/api/applications', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(application)
                });
                
                if (response.ok) {
                    // Remove from pending queue
                    await removePendingApplication(application.id);
                    
                    // Show notification
                    self.registration.showNotification('Application Submitted', {
                        body: `Your application for ${application.internship_title} has been submitted successfully.`,
                        icon: '/static/images/logo.png',
                        data: {
                            url: '/applications'
                        }
                    });
                }
            } catch (error) {
                console.error('Error syncing application:', error);
            }
        });
        
        await Promise.all(promises);
    } catch (error) {
        console.error('Error in syncApplications:', error);
    }
}

/**
 * Syncs profile updates when back online
 */
async function syncProfileUpdates() {
    try {
        // Get pending profile updates from IndexedDB
        const pendingUpdates = await getPendingProfileUpdates();
        
        // Submit each pending update
        const promises = pendingUpdates.map(async update => {
            try {
                const response = await fetch('/api/profile', {
                    method: 'PUT',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(update)
                });
                
                if (response.ok) {
                    // Remove from pending queue
                    await removePendingProfileUpdate(update.id);
                    
                    // Show notification
                    self.registration.showNotification('Profile Updated', {
                        body: 'Your profile has been updated successfully.',
                        icon: '/static/images/logo.png',
                        data: {
                            url: '/profile'
                        }
                    });
                }
            } catch (error) {
                console.error('Error syncing profile update:', error);
            }
        });
        
        await Promise.all(promises);
    } catch (error) {
        console.error('Error in syncProfileUpdates:', error);
    }
}

/**
 * Gets pending applications from IndexedDB
 * @returns {Promise<Array>} Array of pending applications
 */
function getPendingApplications() {
    // This is a placeholder - in a real app, this would interact with IndexedDB
    return Promise.resolve([]);
}

/**
 * Removes a pending application from IndexedDB
 * @param {string} id - The application ID
 * @returns {Promise<void>}
 */
function removePendingApplication(id) {
    // This is a placeholder - in a real app, this would interact with IndexedDB
    return Promise.resolve();
}

/**
 * Gets pending profile updates from IndexedDB
 * @returns {Promise<Array>} Array of pending profile updates
 */
function getPendingProfileUpdates() {
    // This is a placeholder - in a real app, this would interact with IndexedDB
    return Promise.resolve([]);
}

/**
 * Removes a pending profile update from IndexedDB
 * @param {string} id - The update ID
 * @returns {Promise<void>}
 */
function removePendingProfileUpdate(id) {
    // This is a placeholder - in a real app, this would interact with IndexedDB
    return Promise.resolve();
}