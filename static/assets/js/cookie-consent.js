// Cookie Consent Management
(function() {
    'use strict';
    
    const COOKIE_CONSENT_EXPIRY_DAYS = 365; // 1 yıl
    
    class CookieConsent {
        constructor() {
            this.banner = document.getElementById('cookie-consent-banner');
            this.acceptBtn = document.getElementById('accept-cookies');
            this.rejectBtn = document.getElementById('reject-cookies');
            
            // Çeviri metinleri - template'den gelecek
            this.messages = window.cookieMessages || {
                accepted: 'Çerezler kabul edildi. Teşekkürler!',
                rejected: 'Çerezler reddedildi.'
            };
            
            this.init();
        }
        
        init() {
            // Eğer daha önce kabul edilmişse banner'ı gösterme
            if (window.CookieUtils.getConsentStatus()) {
                return;
            }
            
            // Event listener'ları ekle
            this.acceptBtn.addEventListener('click', () => this.acceptCookies());
            this.rejectBtn.addEventListener('click', () => this.rejectCookies());
            
            // Banner'ı göster
            this.showBanner();
        }
        
        showBanner() {
            if (this.banner) {
                this.banner.style.display = 'block';
                // Smooth animation için
                setTimeout(() => {
                    this.banner.style.opacity = '1';
                    this.banner.style.transform = 'translateY(0)';
                }, 100);
            }
        }
        
        hideBanner() {
            if (this.banner) {
                this.banner.style.opacity = '0';
                this.banner.style.transform = 'translateY(100%)';
                setTimeout(() => {
                    this.banner.style.display = 'none';
                }, 300);
            }
        }
        
        acceptCookies() {
            this.setConsent('accepted');
            this.hideBanner();
            window.CookieUtils.enableAnalytics();
            window.CookieUtils.showToast(this.messages.accepted, 'success');
        }
        
        rejectCookies() {
            this.setConsent('rejected');
            this.hideBanner();
            window.CookieUtils.disableAnalytics();
            window.CookieUtils.showToast(this.messages.rejected, 'info');
        }
        
        setConsent(status) {
            const consentData = {
                status: status,
                timestamp: new Date().toISOString(),
                expires: new Date(Date.now() + (COOKIE_CONSENT_EXPIRY_DAYS * 24 * 60 * 60 * 1000)).toISOString()
            };
            
            // localStorage'a kaydet
            try {
                localStorage.setItem('wtagro_cookie_consent', JSON.stringify(consentData));
            } catch (e) {
                console.warn('localStorage not available, using sessionStorage');
                sessionStorage.setItem('wtagro_cookie_consent', JSON.stringify(consentData));
            }
            
            // Cookie olarak da kaydet (fallback için)
            window.CookieUtils.setCookie('wtagro_cookie_consent', JSON.stringify(consentData), COOKIE_CONSENT_EXPIRY_DAYS);
        }
    }
    
    // DOM yüklendiğinde başlat
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', () => {
            new CookieConsent();
        });
    } else {
        new CookieConsent();
    }
    
    // Global erişim için
    window.CookieConsent = CookieConsent;
    
})(); 