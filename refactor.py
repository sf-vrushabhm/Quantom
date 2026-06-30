import re
with open('c:/Users/Admin/Downloads/html Development/Quantom/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Trust badges
html = html.replace('<div class="trust-container">', '<div class="trust-container d-flex flex-wrap justify-content-center gap-4">')

# Features grid
html = html.replace('<div class="features-grid reveal">', '<div class="row g-4 reveal">')
html = html.replace('<div class="feature-card lg">', '<div class="col-12 col-lg-6"><div class="feature-card lg h-100">')
html = html.replace('<div class="feature-card">', '<div class="col-12 col-md-6 col-lg-3"><div class="feature-card h-100">')
html = html.replace('<div class="feature-card wide">', '<div class="col-12 col-lg-6"><div class="feature-card wide h-100">')
# Fix closing divs for feature cards
html = re.sub(r'(<p class="feature-desc">.*?</p>\s*</div>\s*</div>\s*)(?=<!-- Small Feature 1 -->)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<p class="feature-desc">.*?</p>\s*</div>\s*</div>\s*)(?=<!-- Small Feature 2 -->)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<p class="feature-desc">.*?</p>\s*</div>\s*</div>\s*)(?=<!-- Wide Feature -->)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<div style="width: 50px; height: 100px;.*?</div>\s*</div>\s*</div>\s*</div>\s*)(?=</div>\s*</div>\s*</section>)', r'\1</div>\n                ', html, flags=re.DOTALL)

# Stats grid
html = html.replace('<div class="stats-grid">', '<div class="row g-4 text-center justify-content-center">')
html = html.replace('<div class="stat-item">', '<div class="col-6 col-md-3 stat-item">')

# Pricing grid
html = html.replace('<div class="pricing-grid reveal">', '<div class="row g-4 justify-content-center reveal">')
html = html.replace('<div class="card">', '<div class="col-12 col-md-8 col-lg-4"><div class="card h-100">')
html = html.replace('<div class="card featured">', '<div class="col-12 col-md-8 col-lg-4"><div class="card featured h-100">')
# Fix closing divs for pricing cards
html = re.sub(r'(<a href="#" class="btn btn-secondary" style="width: 100%;">Choose Explorer</a>\s*</div>\s*)(?=<!-- Pro Plan \(Featured\) -->)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<a href="#" class="btn btn-primary" style="width: 100%;">Choose Voyager <i class="ph-bold ph-arrow-right"></i></a>\s*</div>\s*)(?=<!-- Enterprise Plan -->)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<a href="#contact" class="btn btn-secondary" style="width: 100%;">Contact Sales</a>\s*</div>\s*)(?=</div>\s*</div>\s*</section>)', r'\1</div>\n                ', html, flags=re.DOTALL)


# Testimonials grid
html = html.replace('<div class="testimonials-grid reveal">', '<div class="row g-4 reveal">')
html = html.replace('<div class="testimonial-card">', '<div class="col-12 col-md-4"><div class="testimonial-card h-100">')
# Fix closing divs for testimonials
html = re.sub(r'(<div class="author-info">\s*<div>Jane Doe</div>\s*<div>CFO, TechFlow Systems</div>\s*</div>\s*</div>\s*</div>\s*)(?=<div class="col-12 col-md-4"><div class="testimonial-card h-100">)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<div class="author-info">\s*<div>Raj Singh</div>\s*<div>VP Finance, GlobalCorp</div>\s*</div>\s*</div>\s*</div>\s*)(?=<div class="col-12 col-md-4"><div class="testimonial-card h-100">)', r'\1</div>\n                    ', html, flags=re.DOTALL)
html = re.sub(r'(<div class="author-info">\s*<div>Anna Kim</div>\s*<div>Controller, ScaleUp Inc</div>\s*</div>\s*</div>\s*</div>\s*)(?=</div>\s*</div>\s*</section>)', r'\1</div>\n                ', html, flags=re.DOTALL)

# Footer grid
html = html.replace('<div class="footer-grid">', '<div class="row g-4 mb-5">')
html = re.sub(r'<div class="footer-col">\s*<a href="#" class="logo"', '<div class="col-12 col-md-12 col-lg-6 footer-col">\n                    <a href="#" class="logo"', html)
html = re.sub(r'<div class="footer-col">\s*<h4>Product</h4>', '<div class="col-6 col-md-4 col-lg-2 footer-col">\n                    <h4>Product</h4>', html)
html = re.sub(r'<div class="footer-col">\s*<h4>Company</h4>', '<div class="col-6 col-md-4 col-lg-2 footer-col">\n                    <h4>Company</h4>', html)
html = re.sub(r'<div class="footer-col">\s*<h4>Legal</h4>', '<div class="col-12 col-md-4 col-lg-2 footer-col">\n                    <h4>Legal</h4>', html)

with open('c:/Users/Admin/Downloads/html Development/Quantom/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('HTML layout rewritten for Bootstrap!')
