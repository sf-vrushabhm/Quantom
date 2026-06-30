import re
with open('c:/Users/Admin/Downloads/html Development/Quantom/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

navbar_bootstrap = """    <!-- Floating Navigation -->
    <nav class="navbar navbar-expand-lg fixed-top nav-wrapper" style="background: transparent;">
        <div class="container nav-container header-glass">
            <a href="#" class="navbar-brand logo"><i class="ph-fill ph-planet"></i> QUANTUM</a>
            <button class="navbar-toggler mobile-menu-btn" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation" style="border: none;">
                <i class="ph-bold ph-list" style="color: var(--fg-primary);"></i>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav mx-auto nav-links">
                    <li class="nav-item"><a class="nav-link text-white" href="#features" aria-current="page">Features</a></li>
                    <li class="nav-item"><a class="nav-link text-white" href="#pricing">Pricing</a></li>
                    <li class="nav-item"><a class="nav-link text-white" href="#testimonials">Customers</a></li>
                    <li class="nav-item"><a class="nav-link text-white" href="#faq">FAQ</a></li>
                </ul>
                <div class="nav-actions d-flex mt-3 mt-lg-0">
                    <a href="#contact" class="btn btn-secondary me-2" style="min-height: 40px; padding: 0 16px; font-size: 14px;">Sign In</a>
                    <a href="#pricing" class="btn btn-primary" style="min-height: 40px; padding: 0 16px; font-size: 14px;">Launch App</a>
                </div>
            </div>
        </div>
    </nav>"""

# Replace old nav
html = re.sub(r'<!-- Floating Navigation -->.*?</div>\s*</header>\s*</div>', navbar_bootstrap, html, flags=re.DOTALL)

with open('c:/Users/Admin/Downloads/html Development/Quantom/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Navbar updated!')
