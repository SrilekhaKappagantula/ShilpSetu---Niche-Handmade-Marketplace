<template>
  <div class="home-page">

    <!-- ===== HERO SECTION ===== -->
    <section class="hero">
      <div class="hero-bg-pattern"></div>
      <div class="container hero-content">
        <div class="hero-text">
          <div class="hero-eyebrow">
            <span class="badge badge-accent">🏺 India's Authentic Handmade Marketplace</span>
          </div>
          <h1 class="hero-title">
            Connecting India's<br/>
            <span class="text-accent">Artisans</span> to the World
          </h1>
          <p class="hero-desc">
            Discover handcrafted treasures made by skilled artisans from 28 Indian states.
            Every purchase tells a story, preserves a heritage, and empowers a maker.
          </p>
          <div class="hero-cta">
            <router-link to="/products" class="btn btn-primary btn-lg">
              Explore Marketplace
            </router-link>
            <router-link to="/meet-the-maker" class="btn btn-outline btn-lg">
              Meet the Makers ▶
            </router-link>
          </div>
        </div>
        <div class="hero-visual">
          <div class="hero-logo-wrap">
            <img src="@/assets/images/logo.jpeg" alt="ShilpSetu" class="hero-logo" />
            <div class="hero-ring hero-ring-1"></div>
            <div class="hero-ring hero-ring-2"></div>
          </div>
        </div>
      </div>

      <!-- Hero Search Bar -->
      <div class="container">
        <div class="hero-search-bar">
          <div class="search-field">
            <span class="search-icon">🔍</span>
            <input v-model="heroSearch" type="text" placeholder="Search crafts, artisans, products..." @keyup.enter="doSearch" />
          </div>
          <div class="search-divider"></div>
          <select v-model="selectedState" class="search-select">
            <option value="">All States</option>
            <option v-for="s in states" :key="s" :value="s">{{ s }}</option>
          </select>
          <div class="search-divider"></div>
          <select v-model="selectedCategory" class="search-select">
            <option value="">All Categories</option>
            <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
          </select>
          <button @click="doSearch" class="btn btn-primary search-go-btn">Search</button>
        </div>
      </div>
    </section>

    <!-- ===== SOCIAL IMPACT STATS ===== -->
    <section class="stats-strip">
      <div class="container stats-grid">
        <div v-for="stat in impactStats" :key="stat.label" class="stat-item">
          <span class="stat-icon">{{ stat.icon }}</span>
          <div>
            <strong class="stat-value">{{ stat.value }}</strong>
            <span class="stat-label">{{ stat.label }}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- ===== TRENDING CATEGORIES ===== -->
    <section class="section">
      <div class="container">
        <div class="section-header">
          <div>
            <h2 class="section-title">Shop by Craft</h2>
            <p class="section-subtitle">India's finest handmade traditions, curated for you</p>
          </div>
          <router-link to="/products" class="btn btn-outline">View All →</router-link>
        </div>
        <div class="categories-grid">
          <router-link
            v-for="cat in trendingCategories"
            :key="cat.slug"
            :to="`/products?category=${cat.slug}`"
            class="category-card"
            :style="{ '--cat-color': cat.color }"
          >
            <span class="cat-icon">{{ cat.icon }}</span>
            <div class="cat-info">
              <h4>{{ cat.name }}</h4>
              <small>{{ cat.count }}+ items</small>
            </div>
            <span class="cat-arrow">→</span>
          </router-link>
        </div>
      </div>
    </section>

    <!-- ===== FEATURED ARTISANS ===== -->
    <section class="section section-muted">
      <div class="container">
        <div class="section-header">
          <div>
            <h2 class="section-title">Featured Artisans</h2>
            <p class="section-subtitle">The hands behind your favourite crafts</p>
          </div>
          <router-link to="/meet-the-maker" class="btn btn-outline">Meet All Makers →</router-link>
        </div>
        <div class="artisans-grid">
          <div v-for="artisan in featuredArtisans" :key="artisan.id" class="artisan-card card">
            <div class="artisan-img-wrap">
              <div
                class="artisan-placeholder"
                :style="{ background: artisan.bg }"
              >
                <img
                  v-if="artisan.profile_image"
                  :src="artisan.profile_image"
                  class="artisan-image"
                />

                <span v-else>
                  {{ artisan.emoji }}
                </span>
              </div>
              <span v-if="artisan.verified" class="verified-badge">✓ Verified</span>
            </div>
            <div class="artisan-body">
              <h4>{{ artisan.name }}</h4>
              <p class="artisan-craft">{{ artisan.craft }}</p>
              <p class="artisan-location">📍 {{ artisan.location }}</p>
              <div class="artisan-footer">
                <span class="badge badge-gold">{{ artisan.experience }}</span>
                <router-link :to="`/artisans/${artisan.id}`" class="btn btn-primary btn-sm">
                  View Profile
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===== MEET THE MAKER PREVIEW ===== -->
    <section class="section mtm-section">
      <div class="container">
        <div class="mtm-content">
          <div class="mtm-text">
            <span class="badge badge-accent">✨ Signature Feature</span>
            <h2 class="section-title" style="margin-top:12px">Meet the Maker</h2>
            <p>
              Go beyond the product. Watch artisans at work, hear their stories, and
              understand the culture behind every creation. Build a personal connection
              with the maker of your purchase.
            </p>
            <ul class="mtm-features">
              <li>🎬 Documentary-style crafting videos</li>
              <li>🏭 Virtual workshop tours</li>
              <li>💬 Artisan interviews & life stories</li>
              <li>🤝 Collaboration & custom order requests</li>
            </ul>
            <router-link to="/meet-the-maker" class="btn btn-primary btn-lg">
              Explore Stories →
            </router-link>
          </div>
          
        </div>
      </div>
    </section>

    <!-- ===== FESTIVAL COLLECTIONS ===== -->
    <section class="section section-muted">
      <div class="container">
        <div class="section-header">
          <div>
            <h2 class="section-title">Festival Collections</h2>
            <p class="section-subtitle">Handmade gifts for every occasion</p>
          </div>
        </div>
        <div class="festivals-grid">
          <router-link
            v-for="fest in festivalCollections"
            :key="fest.slug"
            :to="`/products?collection=${fest.slug}`"
            class="festival-card"
            :style="{ '--fest-bg': fest.bg, '--fest-text': fest.text }"
          >
            <span class="fest-emoji">{{ fest.emoji }}</span>
            <div>
              <h3>{{ fest.name }}</h3>
              <p>{{ fest.desc }}</p>
            </div>
            <span class="fest-cta">Shop Now →</span>
          </router-link>
        </div>
      </div>
    </section>

    <!-- ===== AUTHENTICITY STRIP ===== -->
    <section class="auth-strip">
      <div class="container auth-strip-inner">
        <div v-for="item in authenticityFeatures" :key="item.label" class="auth-item">
          <span class="auth-icon">{{ item.icon }}</span>
          <div>
            <strong>{{ item.label }}</strong>
            <small>{{ item.desc }}</small>
          </div>
        </div>
      </div>
    </section>

    <!-- ===== TESTIMONIALS ===== -->
    <section class="section">
      <div class="container">
        <div class="section-header center">
          <h2 class="section-title">What Our Customers Say</h2>
          <p class="section-subtitle">Real stories from people who love handmade</p>
        </div>
        <div class="testimonials-grid">
          <div v-for="t in testimonials" :key="t.id" class="testimonial-card card">
            <div class="stars">
              {{ '⭐'.repeat(t.rating) }}
            </div>
            <p class="testimonial-text">"{{ t.text }}"</p>
            <div class="testimonial-author">
              <div class="author-avatar" :style="{ background: t.bg }">{{ t.initials }}</div>
              <div>
                <strong>{{ t.name }}</strong>
                <small>{{ t.location }}</small>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===== CTA BANNER ===== -->
    <section class="cta-section">
      <div class="container cta-inner">
        <div class="cta-text">
          <h2>Are You an Artisan?</h2>
          <p>Join ShilpSetu and reach thousands of customers who value authentic handmade crafts. List your products, tell your story, and grow your income.</p>
        </div>
        <div class="cta-actions">
          <router-link to="/register?role=artisan" class="btn btn-accent btn-lg">
            Join as Artisan
          </router-link>
          <a href="#" class="btn btn-outline btn-lg" style="border-color: rgba(255,255,255,0.5); color:#fff;">
            Learn More
          </a>
        </div>
      </div>
    </section>

    <Footer />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import Navbar from '@/components/common/Navbar.vue'
import Footer from '@/components/common/Footer.vue'
import { onMounted } from 'vue'

const router = useRouter()
const heroSearch      = ref('')
const selectedState   = ref('')
const selectedCategory = ref('')

const states = [
  'Rajasthan','Gujarat','West Bengal','Tamil Nadu','Uttar Pradesh',
  'Odisha','Madhya Pradesh','Telangana','Karnataka','Kerala',
  'Assam','Manipur','Andhra Pradesh','Maharashtra','Punjab'
]

const categories = ref([])

function doSearch() {
  const q = heroSearch.value.trim()
  router.push({
    path: '/products',
    query: {
      ...(q && { q }),
      ...(selectedState.value   && { state:    selectedState.value }),
      ...(selectedCategory.value && { category: selectedCategory.value })
    }
  })
}

const API_URL = 'http://localhost:5000/api'

async function loadCategories() {
  try {
    const res = await axios.get(
      `${API_URL}/categories`
    )

    categories.value =
      res.data.map(c => c.name)

    trendingCategories.value =
      res.data.slice(0, 8).map(c => ({
        slug: c.id,
        name: c.name,
        icon: '🏺',
        count: c.product_count || 0,
        color: '#C05A2A'
      }))
  } catch (err) {
    console.error(
      'Category load failed',
      err
    )
  }
}

async function loadArtisans() {
  try {
    const res = await axios.get(
      `${API_URL}/users/artisans`
    )

    featuredArtisans.value =
      res.data.slice(0, 4).map(a => ({
        id: a.id,
        name: a.full_name,
        craft:
          a.specialization ||
          'Handcrafted Products',
        location:
          `${a.city || ''}, ${a.state || ''}`,
        experience:
          a.experience_years
            ? `${a.experience_years} yrs exp`
            : 'Experienced Artisan',
        verified: a.is_verified,
        bg: '#FAE8D4',
        emoji: '🎨'
      }))
  } catch (err) {
    console.error(
      'Artisan load failed',
      err
    )
  }
}

async function loadProductsStats() {

  try {

    const [
      productRes,
      artisanRes,
      ratingRes
    ] = await Promise.all([

      axios.get(
        `${API_URL}/products`
      ),

      axios.get(
        `${API_URL}/users/artisans/count`
      ),

      axios.get(
        `${API_URL}/reviews/average-rating`
      )

    ])

    const products =
      productRes.data

    impactStats.value = [

      {
        icon: '🧑‍🎨',
        value:
          artisanRes.data.count,
        label:
          'Artisans Onboarded'
      },

      {
        icon: '🛍️',
        value:
          products.length,
        label:
          'Products Listed'
      },

      {
        icon: '📂',
        value:
          categories.value.length,
        label:
          'Categories'
      },

      {
        icon: '⭐',
        value:
          `${ratingRes.data.average_rating}/5`,
        label:
          'Avg. Rating'
      }

    ]

  } catch (err) {

    console.error(err)

  }
}

async function loadReviews() {

  try {

    const res = await axios.get(
      `${API_URL}/reviews`
    )

    testimonials.value =
      res.data.map(r => ({

        id: r.id,

        text:
          r.comment,

        name:
          r.user_name,

        initials:
          r.user_name
            .split(' ')
            .map(x => x[0])
            .join(''),

        rating:
          r.rating,

        profile_image:
          r.profile_image,

        bg: '#FAE8D4'

      }))

  } catch (err) {

    console.error(
      'Review load failed',
      err
    )

  }

}

const impactStats = ref([])

const trendingCategories = ref([])

const featuredArtisans = ref([])

const makerPreviews = [
  { id:1, emoji:'🏺', bg:'linear-gradient(135deg,#E8F4EA,#1B6B5A22)', label:'Pottery in Rajasthan' },
  { id:2, emoji:'🎨', bg:'linear-gradient(135deg,#FAE8D4,#C05A2A22)', label:'Madhubani Art Process' },
  { id:3, emoji:'🧵', bg:'linear-gradient(135deg,#E8EAF4,#3A3A9B22)', label:'Handloom Weaving' },
  { id:4, emoji:'🪵', bg:'linear-gradient(135deg,#F4F0E8,#5C2E0E22)', label:'Wood Carving in Kerala' }
]

const festivalCollections = [
  { slug:'diwali',     name:'Diwali Collection',  emoji:'🪔', desc:'Lamps, decor & gifting',    bg:'#FFF3E0', text:'#8B5E00' },
  { slug:'sankranti',  name:'Sankranti Specials', emoji:'🪁', desc:'Traditional crafts & foods', bg:'#E8F4EA', text:'#1B4D3E' },
  { slug:'wedding',    name:'Wedding Collection', emoji:'💐', desc:'Ethnic gifts & trousseau',   bg:'#FAE8F4', text:'#8B2060' },
  { slug:'corporate',  name:'Corporate Gifting',  emoji:'🎁', desc:'Bulk handmade gift sets',    bg:'#E8EAF4', text:'#2E2E8B' }
]

const authenticityFeatures = [
  { icon:'✅', label:'Verified Artisans',  desc:'Aadhaar & skill-verified' },
  { icon:'🏷️', label:'GI Tag Certified',   desc:'Govt. recognised origins' },
  { icon:'🤝', label:'Handmade Assured',   desc:'No machine-made products' },
  { icon:'🚚', label:'Secure Shipping',    desc:'Pan-India delivery' },
  { icon:'↩️', label:'Easy Returns',       desc:'7-day return policy' }
]

const testimonials = ref([])
onMounted(async () => {

  const user =
    JSON.parse(
      localStorage.getItem(
        'shilpsetu_user'
      ) || 'null'
    )

  if (
    user &&
    user.role === 'artisan'
  ) {
    router.replace(
      '/artisan/dashboard'
    )
    return
  }

  await loadCategories()
  await loadArtisans()
  await loadReviews()
  await loadProductsStats()
})
</script>

<style scoped>
/* ===== HERO ===== */
.hero {
  position: relative;
  background: var(--color-bg);
  padding: var(--space-2xl) 0 var(--space-xl);
  overflow: hidden;
}

.hero-bg-pattern {
  position: absolute;
  inset: 0;
  background-image:
    radial-gradient(circle at 80% 20%, rgba(27,107,90,0.08) 0%, transparent 50%),
    radial-gradient(circle at 20% 80%, rgba(192,90,42,0.08) 0%, transparent 50%);
  pointer-events: none;
}

.hero-content {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: var(--space-xl);
  align-items: center;
  margin-bottom: var(--space-xl);
}

.hero-eyebrow { margin-bottom: var(--space-md); }

.hero-title {
  font-size: clamp(2.2rem, 5vw, 3.6rem);
  font-weight: 700;
  line-height: 1.15;
  color: var(--color-text-primary);
  margin-bottom: var(--space-md);
}

.text-accent { color: var(--color-accent); }

.hero-desc {
  font-size: 1.05rem;
  color: var(--color-text-secondary);
  max-width: 540px;
  margin-bottom: var(--space-xl);
  line-height: 1.7;
}

.hero-cta { display: flex; gap: var(--space-md); flex-wrap: wrap; }

.btn-lg { padding: 14px 32px; font-size: 1rem; }

.hero-visual {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: var(--space-lg);
}

.hero-logo-wrap {
  position: relative;
  width: 200px;
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hero-logo {
  width: 160px;
  height: 160px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid var(--color-primary);
  box-shadow: var(--shadow-lg);
  position: relative;
  z-index: 1;
}

.hero-ring {
  position: absolute;
  border-radius: 50%;
  border: 1.5px dashed;
  animation: spin-slow linear infinite;
}

.hero-ring-1 {
  width: 190px;
  height: 190px;
  border-color: rgba(27,107,90,0.3);
  animation-duration: 20s;
}

.hero-ring-2 {
  width: 220px;
  height: 220px;
  border-color: rgba(192,90,42,0.2);
  animation-duration: 30s;
  animation-direction: reverse;
}

@keyframes spin-slow { to { transform: rotate(360deg); } }

/* ===== HERO SEARCH BAR ===== */
.hero-search-bar {
  display: flex;
  align-items: center;
  background: var(--color-bg-card);
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-pill);
  box-shadow: var(--shadow-md);
  overflow: hidden;
  margin-bottom: var(--space-md);
  flex-wrap: wrap;
}

.search-field {
  flex: 2;
  display: flex;
  align-items: center;
  padding: 0 var(--space-md);
  min-width: 200px;
}

.search-icon { font-size: 1.1rem; margin-right: 8px; }

.search-field input {
  flex: 1;
  padding: 14px 0;
  border: none;
  background: transparent;
  font-family: var(--font-body);
  font-size: 0.95rem;
  outline: none;
  color: var(--color-text-primary);
}

.search-divider {
  width: 1px;
  height: 30px;
  background: var(--color-border);
}

.search-select {
  flex: 1;
  padding: 14px var(--space-md);
  border: none;
  background: transparent;
  font-family: var(--font-body);
  font-size: 0.9rem;
  color: var(--color-text-secondary);
  outline: none;
  cursor: pointer;
  min-width: 140px;
}

.search-go-btn {
  border-radius: 0 var(--radius-pill) var(--radius-pill) 0;
  padding: 14px 28px;
}

/* ===== STATS STRIP ===== */
.stats-strip {
  background: var(--color-primary);
  padding: var(--space-lg) 0;
}
.artisan-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.stats-grid {
  display: flex;
  justify-content: space-around;
  flex-wrap: wrap;
  gap: var(--space-lg);
}

.stat-item {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  color: rgba(255,255,255,0.9);
}

.stat-icon { font-size: 1.8rem; }

.stat-value {
  display: block;
  font-size: 1.4rem;
  font-weight: 700;
  color: #fff;
  font-family: var(--font-display);
}

.stat-label {
  display: block;
  font-size: 0.8rem;
  opacity: 0.8;
}

/* ===== SECTION HEADER ===== */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: var(--space-xl);
}

.section-header.center {
  flex-direction: column;
  align-items: center;
  text-align: center;
}

/* ===== CATEGORIES GRID ===== */
.categories-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-md);
}

.category-card {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md) var(--space-lg);
  background: var(--color-bg-card);
  border: 1.5px solid var(--color-border-light);
  border-radius: var(--radius-lg);
  text-decoration: none;
  transition: all var(--transition-base);
  color: var(--color-text-primary);
}

.category-card:hover {
  border-color: var(--cat-color, var(--color-primary));
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

.cat-icon { font-size: 2rem; flex-shrink: 0; }

.cat-info h4 {
  font-size: 0.9rem;
  font-weight: 600;
  margin-bottom: 2px;
  font-family: var(--font-body);
}

.cat-info small {
  font-size: 0.78rem;
  color: var(--color-text-muted);
}

.cat-arrow {
  margin-left: auto;
  color: var(--cat-color, var(--color-primary));
  opacity: 0;
  transition: opacity var(--transition-fast);
}

.category-card:hover .cat-arrow { opacity: 1; }

/* ===== SECTION MUTED ===== */
.section-muted {
  background: var(--color-bg-muted);
}

/* ===== ARTISANS GRID ===== */
.artisans-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-lg);
}

.artisan-card { display: flex; flex-direction: column; }

.artisan-img-wrap {
  position: relative;
  aspect-ratio: 1;
  overflow: hidden;
}

.artisan-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 4rem;
}

.verified-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: var(--color-primary);
  color: #fff;
  font-size: 0.7rem;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
}

.artisan-body {
  padding: var(--space-md);
  display: flex;
  flex-direction: column;
  flex: 1;
}

.artisan-body h4 {
  font-size: 1rem;
  margin-bottom: 4px;
}

.artisan-craft {
  font-size: 0.85rem;
  color: var(--color-accent);
  font-weight: 600;
  margin-bottom: 4px !important;
}

.artisan-location {
  font-size: 0.8rem;
  color: var(--color-text-muted) !important;
  margin-bottom: var(--space-md) !important;
}

.artisan-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: auto;
}

/* ===== MEET THE MAKER ===== */
.mtm-section { background: var(--color-bg); }

.mtm-content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-2xl);
  align-items: center;
}

.mtm-text p {
  margin-bottom: var(--space-md);
  font-size: 1rem;
  line-height: 1.7;
}

.mtm-features {
  list-style: none;
  margin-bottom: var(--space-xl);
}

.mtm-features li {
  padding: 8px 0;
  font-size: 0.95rem;
  color: var(--color-text-secondary);
  border-bottom: 1px solid var(--color-border-light);
}

.mtm-video-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-md);
}

.video-thumb p {
  font-size: 0.8rem;
  color: var(--color-text-muted);
  margin-top: 6px;
  text-align: center;
}

.video-placeholder {
  aspect-ratio: 4/3;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  cursor: pointer;
  transition: transform var(--transition-base);
}

.video-placeholder:hover { transform: scale(1.03); }

.play-btn {
  position: absolute;
  background: rgba(255,255,255,0.9);
  width: 48px;
  height: 48px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  z-index: 1;
}

.video-emoji {
  position: absolute;
  font-size: 3.5rem;
  opacity: 0.3;
}

/* ===== FESTIVALS GRID ===== */
.festivals-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--space-md);
}

.festival-card {
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
  padding: var(--space-xl);
  border-radius: var(--radius-xl);
  background: var(--fest-bg, #F9F4EE);
  text-decoration: none;
  color: var(--fest-text, var(--color-text-primary));
  transition: all var(--transition-base);
  border: 1.5px solid transparent;
}

.festival-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
  border-color: var(--fest-text, var(--color-primary));
}

.fest-emoji { font-size: 2.5rem; }

.festival-card h3 {
  font-size: 1.1rem;
  color: inherit;
  margin-bottom: 4px;
}

.festival-card p {
  font-size: 0.85rem;
  color: inherit;
  opacity: 0.7;
}

.fest-cta {
  display: block;
  font-size: 0.85rem;
  font-weight: 600;
  color: inherit;
  margin-top: auto;
  padding-top: var(--space-sm);
}

/* ===== AUTHENTICITY STRIP ===== */
.auth-strip {
  background: var(--color-bg-dark);
  padding: var(--space-xl) 0;
}

.auth-strip-inner {
  display: flex;
  justify-content: space-around;
  flex-wrap: wrap;
  gap: var(--space-lg);
}

.auth-item {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  color: rgba(249,244,238,0.9);
}

.auth-icon { font-size: 1.8rem; }

.auth-item strong {
  display: block;
  font-size: 0.9rem;
  color: #fff;
  margin-bottom: 2px;
}

.auth-item small {
  font-size: 0.78rem;
  opacity: 0.7;
}

/* ===== TESTIMONIALS ===== */
.testimonials-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-lg);
}

.testimonial-card {
  padding: var(--space-lg);
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.stars { font-size: 0.85rem; }

.testimonial-text {
  font-size: 0.9rem;
  line-height: 1.7;
  color: var(--color-text-secondary) !important;
  flex: 1;
}

.testimonial-author {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
}

.author-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.85rem;
  flex-shrink: 0;
}

.testimonial-author strong {
  display: block;
  font-size: 0.9rem;
}

.testimonial-author small {
  font-size: 0.78rem;
  color: var(--color-text-muted);
}

/* ===== CTA SECTION ===== */
.cta-section {
  background: var(--color-accent);
  padding: var(--space-2xl) 0;
}

.cta-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: var(--space-xl);
}

.cta-text h2 {
  font-size: 2rem;
  color: #fff;
  margin-bottom: var(--space-sm);
}

.cta-text p {
  color: rgba(255,255,255,0.85);
  max-width: 540px;
}

.cta-actions {
  display: flex;
  gap: var(--space-md);
  flex-shrink: 0;
}

.cta-actions .btn-accent {
  background: #fff;
  color: var(--color-accent);
}

/* ===== RESPONSIVE ===== */
@media (max-width: 1100px) {
  .categories-grid { grid-template-columns: repeat(3, 1fr); }
  .festivals-grid  { grid-template-columns: repeat(2, 1fr); }
  .artisans-grid   { grid-template-columns: repeat(2, 1fr); }
  .testimonials-grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 768px) {
  .hero-content { grid-template-columns: 1fr; text-align: center; }
  .hero-visual { display: none; }
  .hero-cta { justify-content: center; }
  .hero-desc { margin: 0 auto var(--space-xl); }
  .categories-grid { grid-template-columns: repeat(2, 1fr); }
  .festivals-grid  { grid-template-columns: 1fr; }
  .artisans-grid   { grid-template-columns: 1fr; }
  .testimonials-grid { grid-template-columns: 1fr; }
  .mtm-content { grid-template-columns: 1fr; }
  .cta-inner { flex-direction: column; text-align: center; }
  .section-header { flex-direction: column; align-items: flex-start; gap: var(--space-md); }
  .hero-search-bar { border-radius: var(--radius-lg); }
  .search-go-btn { border-radius: var(--radius-md); }
  .stats-grid { justify-content: center; }
}

@media (max-width: 480px) {
  .categories-grid { grid-template-columns: 1fr; }
}
</style>
