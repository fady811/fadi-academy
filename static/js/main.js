(function() {
    "use strict";

    /* ================= NAVBAR ================= */
    const navbar = document.getElementById('navbar');
    const backTop = document.getElementById('backTop');
    
    window.addEventListener('scroll', function() {
        const y = window.scrollY;
        if (navbar) {
            navbar.classList.toggle('scrolled', y > 40);
        }
        if (backTop) {
            backTop.classList.toggle('show', y > 500);
        }
    }, { passive: true });
    
    if (backTop) {
        backTop.addEventListener('click', function() {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    /* ================= MOBILE MENU ================= */
    const navToggle = document.getElementById('navToggle');
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileClose = document.getElementById('mobileClose');
    
    function closeMenu() {
        if (mobileMenu) {
            mobileMenu.classList.remove('open');
            mobileMenu.setAttribute('aria-hidden', 'true');
        }
    }
    
    if (navToggle) {
        navToggle.addEventListener('click', function() {
            if (mobileMenu) {
                mobileMenu.classList.add('open');
                mobileMenu.setAttribute('aria-hidden', 'false');
            }
        });
    }
    
    if (mobileClose) {
        mobileClose.addEventListener('click', closeMenu);
    }
    
    if (mobileMenu) {
        mobileMenu.querySelectorAll('a').forEach(function(a) {
            a.addEventListener('click', closeMenu);
        });
    }

    /* ================= RIPPLE EFFECT ================= */
    document.querySelectorAll('.btn').forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            const r = document.createElement('span');
            r.className = 'ripple';
            const rect = this.getBoundingClientRect();
            r.style.left = (e.clientX - rect.left) + 'px';
            r.style.top = (e.clientY - rect.top) + 'px';
            this.appendChild(r);
            setTimeout(function() { r.remove(); }, 650);
        });
    });

    /* ================= REVEAL ON SCROLL ================= */
    const revealEls = document.querySelectorAll('.reveal, .reveal-scale, .rm-item');
    
    const io = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('in');
                io.unobserve(entry.target);
            }
        });
    }, { threshold: 0.15 });
    
    document.querySelectorAll('.reveal:not(.in), .reveal-scale:not(.in), .rm-item').forEach(function(el) {
        io.observe(el);
    });

    /* ================= COUNTERS ================= */
    const counters = document.querySelectorAll('.stat-num');
    const counterIO = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                const el = entry.target;
                const target = parseInt(el.dataset.count, 10);
                let cur = 0;
                const step = Math.max(1, Math.round(target / 60));
                const timer = setInterval(function() {
                    cur += step;
                    if (cur >= target) {
                        cur = target;
                        clearInterval(timer);
                    }
                    el.textContent = cur + '+';
                }, 25);
                counterIO.unobserve(el);
            }
        });
    }, { threshold: 0.5 });
    
    counters.forEach(function(c) { counterIO.observe(c); });

    /* ================= TYPING EFFECT ================= */
    const typingPhrases = ["مهندس برمجيات يعلّم", "خبرة حقيقية من السوق", "عقلية مبرمج محترف"];
    const typingEl = document.getElementById('typingText');
    let pIdx = 0, cIdx = 0, deleting = false;
    
    function typeLoop() {
        if (!typingEl) return;
        const phrase = typingPhrases[pIdx];
        if (!deleting) {
            cIdx++;
            typingEl.textContent = phrase.slice(0, cIdx);
            if (cIdx === phrase.length) {
                deleting = true;
                setTimeout(typeLoop, 1400);
                return;
            }
        } else {
            cIdx--;
            typingEl.textContent = phrase.slice(0, cIdx);
            if (cIdx === 0) {
                deleting = false;
                pIdx = (pIdx + 1) % typingPhrases.length;
            }
        }
        setTimeout(typeLoop, deleting ? 35 : 65);
    }
    typeLoop();

    /* ================= FAQ ACCORDION ================= */
    document.querySelectorAll('.faq-item').forEach(function(item) {
        const q = item.querySelector('.faq-q');
        const a = item.querySelector('.faq-a');
        if (q && a) {
            q.addEventListener('click', function() {
                const isActive = item.classList.contains('active');
                document.querySelectorAll('.faq-item.active').forEach(function(other) {
                    other.classList.remove('active');
                    const otherA = other.querySelector('.faq-a');
                    if (otherA) {
                        otherA.style.maxHeight = null;
                    }
                });
                if (!isActive) {
                    item.classList.add('active');
                    a.style.maxHeight = a.scrollHeight + 'px';
                }
            });
        }
    });

    /* ================= RADIO GROUP ================= */
    document.querySelectorAll('.radio-opt').forEach(function(opt) {
        opt.addEventListener('click', function() {
            const group = this.closest('.radio-group');
            if (group) {
                group.querySelectorAll('.radio-opt').forEach(function(o) {
                    o.classList.remove('selected');
                });
                this.classList.add('selected');
                const input = this.querySelector('input');
                if (input) {
                    input.checked = true;
                }
            }
        });
    });

})();