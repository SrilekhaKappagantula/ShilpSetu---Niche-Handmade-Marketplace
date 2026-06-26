<template>
  <footer class="footer">
    <div class="container footer-grid">
      <!-- Brand Column -->
      <div class="footer-brand">
        <div class="footer-logo">
          <img src="@/assets/images/logo.jpeg" alt="ShilpSetu" />
          <span>ShilpSetu</span>
        </div>
        <p>Connecting India's artisans to the world. Every purchase supports a craft, preserves a heritage.</p>
        <div class="social-links">
          <a href="#" aria-label="Instagram">📸</a>
          <a href="#" aria-label="Facebook">👥</a>
          <a href="#" aria-label="YouTube">▶️</a>
          <a href="#" aria-label="Pinterest">📌</a>
        </div>
      </div>

      <!-- Marketplace -->
      <div class="footer-col">
        <h4>Marketplace</h4>
        <nav>
          <router-link to="/products">Browse All Products</router-link>
          <router-link to="/products?filter=gi-tagged">GI-Tagged Crafts</router-link>
          <router-link to="/products?category=handloom">Handloom Sarees</router-link>
          <router-link to="/products?category=pottery">Pottery</router-link>
          <router-link to="/products?category=jewelry">Tribal Jewelry</router-link>
          <router-link to="/products?filter=gifting">Corporate Gifting</router-link>
        </nav>
      </div>

      <!-- Artisans -->
      <div class="footer-col">
        <h4>For Artisans</h4>
        <nav>
          <router-link to="/register?role=artisan">Join as Artisan</router-link>
          <router-link to="/artisan/dashboard">Artisan Dashboard</router-link>
          <router-link to="/meet-the-maker">Meet the Maker</router-link>
          <a href="#">Verification Process</a>
          <a href="#">GI Tag Guide</a>
        </nav>
      </div>

      <!-- Support -->
      <div class="footer-col">
        <h4>Support</h4>
        <nav>
          <a href="#">Help Center</a>
          <a href="#">Shipping Info</a>
          <a href="#">Returns & Refunds</a>
          <a href="#">Track Order</a>
          <a href="#">Contact Us</a>
        </nav>
      </div>
    </div>

    <div class="footer-bottom">
      <div class="container footer-bottom-inner">
        <p>© {{ year }} ShilpSetu. Made with ♥ for India's artisans.</p>
        <div class="footer-legal">
          <a href="#">Privacy Policy</a>
          <a href="#">Terms of Service</a>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup>
const year = new Date().getFullYear()
</script>

<style scoped>
.footer {
  background: var(--color-bg-dark);
  color: var(--color-text-on-dark);
  padding-top: var(--space-2xl);
}

.footer-grid {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  gap: var(--space-xl);
  padding-bottom: var(--space-2xl);
}

.footer-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: var(--space-md);
}

.footer-logo img {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--color-gold);
}

.footer-logo span {
  font-family: var(--font-display);
  font-size: 1.4rem;
  font-weight: 700;
  color: var(--color-gold-light);
}

.footer-brand p {
  color: rgba(249,244,238,0.6);
  font-size: 0.9rem;
  line-height: 1.7;
  margin-bottom: var(--space-md);
}

.social-links {
  display: flex;
  gap: var(--space-sm);
}

.social-links a {
  font-size: 1.4rem;
  opacity: 0.7;
  transition: opacity var(--transition-fast);
}

.social-links a:hover { opacity: 1; }

.footer-col h4 {
  font-family: var(--font-display);
  font-size: 1rem;
  color: var(--color-gold-light);
  margin-bottom: var(--space-md);
}

.footer-col nav {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.footer-col nav a {
  color: rgba(249,244,238,0.6);
  font-size: 0.875rem;
  text-decoration: none;
  transition: color var(--transition-fast);
}

.footer-col nav a:hover { color: var(--color-gold-light); }

.footer-bottom {
  border-top: 1px solid rgba(255,255,255,0.1);
  padding: var(--space-md) 0;
}

.footer-bottom-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.footer-bottom p {
  font-size: 0.85rem;
  color: rgba(249,244,238,0.5);
}

.footer-legal {
  display: flex;
  gap: var(--space-md);
}

.footer-legal a {
  font-size: 0.85rem;
  color: rgba(249,244,238,0.5);
  text-decoration: none;
  transition: color var(--transition-fast);
}

.footer-legal a:hover { color: var(--color-gold-light); }

@media (max-width: 1024px) {
  .footer-grid { grid-template-columns: 1fr 1fr; }
  .footer-brand { grid-column: 1 / -1; }
}

@media (max-width: 640px) {
  .footer-grid { grid-template-columns: 1fr; }
  .footer-bottom-inner { flex-direction: column; gap: var(--space-sm); text-align: center; }
}
</style>
