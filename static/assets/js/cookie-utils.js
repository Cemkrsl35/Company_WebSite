// Cookie Utilities - Yardımcı fonksiyonlar
(function() {
    'use strict';
    
    const COOKIE_CONSENT_KEY = 'wtagro_cookie_consent';
    
    // Global fonksiyonlar
    window.CookieUtils = {
        // Çerez kabul etme durumunu kontrol et
        getConsentStatus: function() {
            let consentData = null;
            
            // localStorage'dan kontrol et
            try {
                const stored = localStorage.getItem(COOKIE_CONSENT_KEY);
                if (stored) {
                    consentData = JSON.parse(stored);
                }
            } catch (e) {
                // sessionStorage'dan dene
                try {
                    const stored = sessionStorage.getItem(COOKIE_CONSENT_KEY);
                    if (stored) {
                        consentData = JSON.parse(stored);
                    }
                } catch (e2) {
                    console.warn('Storage not available');
                }
            }
            
            // localStorage'da yoksa cookie'den kontrol et
            if (!consentData) {
                const cookieValue = this.getCookie(COOKIE_CONSENT_KEY);
                if (cookieValue) {
                    try {
                        consentData = JSON.parse(cookieValue);
                    } catch (e) {
                        console.warn('Invalid cookie data');
                    }
                }
            }
            
            if (consentData) {
                // Süre kontrolü
                const expiryDate = new Date(consentData.expires);
                if (expiryDate > new Date()) {
                    return consentData.status;
                } else {
                    // Süresi dolmuşsa temizle
                    this.clearConsent();
                }
            }
            
            return null;
        },
        
        // Cookie oku
        getCookie: function(name) {
            const nameEQ = name + '=';
            const ca = document.cookie.split(';');
            for (let i = 0; i < ca.length; i++) {
                let c = ca[i];
                while (c.charAt(0) === ' ') c = c.substring(1, c.length);
                if (c.indexOf(nameEQ) === 0) return decodeURIComponent(c.substring(nameEQ.length, c.length));
            }
            return null;
        },
        
        // Cookie yaz
        setCookie: function(name, value, days) {
            const expires = new Date();
            expires.setTime(expires.getTime() + (days * 24 * 60 * 60 * 1000));
            document.cookie = name + '=' + encodeURIComponent(value) + ';expires=' + expires.toUTCString() + ';path=/';
        },
        
        // Cookie sil
        deleteCookie: function(name) {
            document.cookie = name + '=;expires=Thu, 01 Jan 1970 00:00:00 UTC;path=/;';
        },
        
        // Çerez tercihlerini temizle
        clearConsent: function() {
            try {
                localStorage.removeItem(COOKIE_CONSENT_KEY);
                sessionStorage.removeItem(COOKIE_CONSENT_KEY);
            } catch (e) {
                console.warn('Could not clear storage');
            }
            
            this.deleteCookie(COOKIE_CONSENT_KEY);
        },
        
        // Analytics'i etkinleştir
        enableAnalytics: function() {
            console.log('Analytics enabled');
            
            // Google Analytics
            if (typeof gtag !== 'undefined') {
                gtag('consent', 'update', {
                    'analytics_storage': 'granted'
                });
            }
            
            // Facebook Pixel
            if (typeof fbq !== 'undefined') {
                fbq('consent', 'grant');
            }
            
            // Diğer analytics kodları buraya eklenebilir
        },
        
        // Analytics'i devre dışı bırak
        disableAnalytics: function() {
            console.log('Analytics disabled');
            
            // Google Analytics
            if (typeof gtag !== 'undefined') {
                gtag('consent', 'update', {
                    'analytics_storage': 'denied'
                });
            }
            
            // Facebook Pixel
            if (typeof fbq !== 'undefined') {
                fbq('consent', 'revoke');
            }
        },
        
        // Toast mesajı göster
        showToast: function(message, type = 'info') {
            const toast = document.createElement('div');
            toast.className = 'cookie-toast';
            toast.textContent = message;
            
            const bgColor = type === 'success' ? '#28a745' : 
                           type === 'error' ? '#dc3545' : '#17a2b8';
            
            toast.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                background: ${bgColor};
                color: white;
                padding: 12px 20px;
                border-radius: 5px;
                z-index: 10000;
                font-size: 14px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.2);
                transform: translateX(100%);
                transition: transform 0.3s ease;
                font-weight: 500;
            `;
            
            document.body.appendChild(toast);
            
            setTimeout(() => {
                toast.style.transform = 'translateX(0)';
            }, 100);
            
            setTimeout(() => {
                toast.style.transform = 'translateX(100%)';
                setTimeout(() => {
                    if (document.body.contains(toast)) {
                        document.body.removeChild(toast);
                    }
                }, 300);
            }, 3000);
        }
    };
    
    // Sayfa yüklendiğinde analytics durumunu kontrol et
    document.addEventListener('DOMContentLoaded', function() {
        const consentStatus = window.CookieUtils.getConsentStatus();
        
        if (consentStatus === 'accepted') {
            window.CookieUtils.enableAnalytics();
        } else if (consentStatus === 'rejected') {
            window.CookieUtils.disableAnalytics();
        }
    });
    
})(); 