
        // ====================================================================
        // PRICING TOGGLE LOGIC
        // ====================================================================
        const priceData = {
            starter: { monthly: '$99', annual: '$79' },
            pro: { monthly: '$249', annual: '$199' }
        };

        const radios = document.querySelectorAll('input[name="billing"]');
        const starterEl = document.getElementById('price-starter');
        const proEl = document.getElementById('price-pro');
        
        // Create an aria-live region for screen readers
        const liveRegion = document.createElement('div');
        liveRegion.setAttribute('aria-live', 'polite');
        liveRegion.setAttribute('aria-atomic', 'true');
        liveRegion.classList.add('sr-only');
        document.body.appendChild(liveRegion);

        function updatePricing() {
            const isAnnual = document.getElementById('annual').checked;
            const period = isAnnual ? 'annual' : 'monthly';
            
            starterEl.innerHTML = `${priceData.starter[period]}<span>/mo</span>`;
            proEl.innerHTML = `${priceData.pro[period]}<span>/mo</span>`;
            
            const announcement = `Pricing updated to ${period} billing. Explorer is now ${priceData.starter[period]} dollars per month. Voyager is now ${priceData.pro[period]} dollars per month.`;
            liveRegion.textContent = announcement;
        }

        radios.forEach(radio => {
            radio.addEventListener('change', updatePricing);
        });

        // ====================================================================
        // FORM VALIDATION LOGIC
        // ====================================================================
        const form = document.getElementById('demo-form');
        const emailInput = document.getElementById('email');
        const nameInput = document.getElementById('name');
        const companyInput = document.getElementById('company');
        const errorSummary = document.getElementById('form-error-summary');
        const submitBtn = document.getElementById('submit-btn');

        form.addEventListener('submit', (e) => {
            e.preventDefault();
            let hasErrors = false;
            
            // Reset states
            emailInput.setAttribute('aria-invalid', 'false');
            nameInput.setAttribute('aria-invalid', 'false');
            companyInput.setAttribute('aria-invalid', 'false');
            errorSummary.classList.remove('visible');
            errorSummary.style.display = 'none';

            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            const email = emailInput.value.trim();
            const name = nameInput.value.trim();
            const company = companyInput.value.trim();
            
            if (!emailRegex.test(email) || !email.includes('.')) {
                emailInput.setAttribute('aria-invalid', 'true');
                hasErrors = true;
            }
            
            if (name === '') {
                nameInput.setAttribute('aria-invalid', 'true');
                hasErrors = true;
            }

            if (company === '') {
                companyInput.setAttribute('aria-invalid', 'true');
                hasErrors = true;
            }

            if (hasErrors) {
                errorSummary.classList.add('visible');
                errorSummary.style.display = 'block';
                // Focus first invalid field
                if (nameInput.getAttribute('aria-invalid') === 'true') {
                    nameInput.focus();
                } else if (emailInput.getAttribute('aria-invalid') === 'true') {
                    emailInput.focus();
                } else {
                    companyInput.focus();
                }
            } else {
                // Simulate loading state
                submitBtn.setAttribute('aria-busy', 'true');
                submitBtn.setAttribute('aria-disabled', 'true');
                submitBtn.disabled = true;
                submitBtn.innerHTML = 'Initiating... <i class="ph-bold ph-spinner"></i>';

                setTimeout(() => {
                    submitBtn.removeAttribute('aria-busy');
                    submitBtn.removeAttribute('aria-disabled');
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = 'Request Demo <i class="ph-bold ph-rocket-launch"></i>';
                    
                    // Simulate success message in UI instead of alert
                    const successMsg = document.createElement('div');
                    successMsg.style.cssText = 'padding: 16px; background: rgba(74, 222, 128, 0.1); border: 1px solid #4ade80; color: #4ade80; border-radius: 12px; text-align: center; margin-top: 16px; font-weight: bold;';
                    successMsg.setAttribute('role', 'status');
                    successMsg.textContent = 'Launch sequence initiated! We will contact you shortly.';
                    form.appendChild(successMsg);
                    form.reset();
                    
                    setTimeout(() => successMsg.remove(), 5000);
                }, 1500);
            }
        });

        // Clear error on typing
        [emailInput, nameInput, companyInput].forEach(input => {
            input.addEventListener('input', () => {
                if (input.getAttribute('aria-invalid') === 'true') {
                    input.setAttribute('aria-invalid', 'false');
                }
            });
        });

        // ====================================================================
        // SCROLL ANIMATIONS (Intersection Observer)
        // ====================================================================
        const reveals = document.querySelectorAll('.reveal');

        const revealObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    revealObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' });

        reveals.forEach(el => {
            revealObserver.observe(el);
        });

        // ====================================================================
        // 3D TILT EFFECT ON DASHBOARD MOCKUP (Desktop only)
        // ====================================================================
        const mockupWrapper = document.querySelector('.dashboard-mockup-wrapper');
        const heroSection = document.querySelector('.hero');

        // Check if device supports hover and fine pointer (desktop)
        const canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
        const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

        if (mockupWrapper && heroSection && canHover && !prefersReducedMotion) {
            heroSection.addEventListener('mousemove', (e) => {
                const rect = heroSection.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                const rotateX = (y - centerY) / 50;
                const rotateY = (centerX - x) / 50;
                
                mockupWrapper.style.transform = `rotateX(${15 + rotateX}deg) rotateY(${-5 + rotateY}deg) translateY(0)`;
            });

            heroSection.addEventListener('mouseleave', () => {
                mockupWrapper.style.transform = 'rotateX(15deg) rotateY(-5deg)';
            });
        }

        // ====================================================================
        // MOBILE MENU LOGIC
        // ====================================================================
        const mobileBtn = document.querySelector('.mobile-menu-btn');
        const navLinks = document.querySelector('.nav-links');
        
        if (mobileBtn && navLinks) {
            mobileBtn.addEventListener('click', () => {
                navLinks.classList.toggle('active');
                const icon = mobileBtn.querySelector('i');
                if (navLinks.classList.contains('active')) {
                    icon.classList.remove('ph-list');
                    icon.classList.add('ph-x');
                } else {
                    icon.classList.remove('ph-x');
                    icon.classList.add('ph-list');
                }
            });

            // Close menu when clicking a link
            navLinks.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => {
                    navLinks.classList.remove('active');
                    const icon = mobileBtn.querySelector('i');
                    icon.classList.remove('ph-x');
                    icon.classList.add('ph-list');
                });
            });
        }
    
