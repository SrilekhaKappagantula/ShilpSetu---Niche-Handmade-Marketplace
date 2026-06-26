<template>
  <header class="navbar" :class="{ scrolled: isScrolled }">
    <div class="container navbar-inner">
      <!-- Logo -->
      <router-link to="/" class="navbar-logo">
        <img src="@/assets/images/logo.jpeg" alt="ShilpSetu" class="logo-img" />
        <span class="logo-text">ShilpSetu</span>
      </router-link>

      <!-- Desktop Nav Links -->
      <nav class="navbar-nav">

        <!-- BUYER -->

        <template v-if="!isArtisan && !isAdmin">

          <router-link to="/products">
            Marketplace
          </router-link>

          <router-link to="/meet-the-maker">
            Meet the Maker
          </router-link>

          <router-link to="/products?filter=gi-tagged">
            GI Crafts
          </router-link>

          <router-link to="/products?filter=gifting">
            Gifting
          </router-link>

          <router-link
            to="/artisans"
            class="nav-link"
          >
            Artisans
          </router-link>

          <router-link
            to="/wishlist"
          >
            ❤️ Wishlist
          </router-link>

        </template>

        <!-- ARTISAN -->

        <template v-else-if="isArtisan">

          <router-link to="/artisan/dashboard">
            Dashboard
          </router-link>

          <router-link to="/artisan/products">
            My Products
          </router-link>

          <router-link to="/artisan/products/add">
            Add Product
          </router-link>

          <router-link to="/artisan/profile">
            Profile
          </router-link>



          <router-link to="/artisan/stories">
            Stories
          </router-link>

        </template>

        <!-- ADMIN -->

        <template v-else>

          <router-link to="/admin/dashboard">
            Dashboard
          </router-link>

        </template>

      </nav>

      <!-- Search Bar -->
      <div v-if="!isArtisan && !isAdmin" class="navbar-search">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search crafts, artisans, states..."
          @keyup.enter="handleSearch"
          class="search-input"
        />
        <button @click="handleSearch" class="search-btn" aria-label="Search">
          🔍
        </button>
      </div>

      <!-- Right Actions -->
      <div class="navbar-actions">
        <router-link v-if="!isArtisan && !isAdmin" to="/cart"class="action-btn">
          🛒
          <span v-if="cartCount > 0" class="cart-badge">{{ cartCount }}</span>
        </router-link>

        <template v-if="isLoggedIn">
          <router-link v-if="!isArtisan && !isAdmin" to="/orders" class="action-btn">
            📦
          </router-link>
          <div class="user-menu">
            <button @click="toggleUserMenu" class="user-avatar">
              {{ userInitials }}
            </button>
            <div v-if="showUserMenu" class="dropdown">
              <router-link
                v-if="isArtisan"
                to="/artisan/dashboard"
              >
                Dashboard
              </router-link>

              <router-link
                v-if="isArtisan"
                to="/artisan/profile"
              >
                My Profile
              </router-link>

              <router-link
                v-if="isAdmin"
                to="/admin/dashboard"
              >
                Admin Panel
              </router-link>

              <router-link
                v-if="!isArtisan && !isAdmin"
                to="/buyer/profile"
              >
                My Profile
              </router-link>

              <router-link
                v-if="!isArtisan && !isAdmin"
                to="/orders"
              >
                My Orders
              </router-link>

              <button
                @click="logout"
                class="dropdown-logout"
              >
                Logout
              </button>

            </div>
          </div>
        </template>

        <template v-else>
          <router-link to="/login"    class="btn btn-ghost btn-sm">Login</router-link>
          <router-link to="/register" class="btn btn-primary btn-sm">Sign Up</router-link>
        </template>

        <!-- Mobile Menu Toggle -->
        <button @click="toggleMobileMenu" class="mobile-toggle" aria-label="Menu">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>

    <!-- Mobile Menu -->
    <div
  v-if="showMobileMenu"
  class="mobile-menu"
>

  <!-- BUYER -->

  <template v-if="!isArtisan && !isAdmin">

    <router-link
      to="/products"
      @click="closeMobileMenu"
    >
      Marketplace
    </router-link>

    <router-link
      to="/meet-the-maker"
      @click="closeMobileMenu"
    >
      Meet the Maker
    </router-link>

    <router-link
      to="/cart"
      @click="closeMobileMenu"
    >
      Cart
    </router-link>

  </template>

  <!-- ARTISAN -->

  <template v-else-if="isArtisan">

    <router-link
      to="/artisan/dashboard"
      @click="closeMobileMenu"
    >
      Dashboard
    </router-link>

    <router-link
      to="/artisan/products"
      @click="closeMobileMenu"
    >
      My Products
    </router-link>

    <router-link
      to="/artisan/products/add"
      @click="closeMobileMenu"
    >
      Add Product
    </router-link>

    <router-link
      to="/artisan/profile"
      @click="closeMobileMenu"
    >
      Profile
    </router-link>

  </template>

</div>
  </header>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/context/authStore'
import { useCartStore } from '@/context/cartStore'

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()

const searchQuery    = ref('')
const isScrolled     = ref(false)
const showMobileMenu = ref(false)
const showUserMenu   = ref(false)

const isLoggedIn  = computed(() => authStore.isLoggedIn)
const isArtisan   = computed(() => authStore.user?.role === 'artisan')
const isAdmin     = computed(() => authStore.user?.role === 'admin')
const cartCount   = computed(() => cartStore.totalItems)
const userInitials = computed(() => {
  const name = authStore.user?.name || ''
  return name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2)
})

function handleSearch() {
  if (searchQuery.value.trim()) {
    router.push({ path: '/products', query: { q: searchQuery.value.trim() } })
    searchQuery.value = ''
  }
}

function toggleMobileMenu() { showMobileMenu.value = !showMobileMenu.value }
function closeMobileMenu()  { showMobileMenu.value = false }
function toggleUserMenu()   { showUserMenu.value = !showUserMenu.value }
function logout() {
  authStore.logout()
  showUserMenu.value = false
  router.push('/')
}

function handleScroll() { isScrolled.value = window.scrollY > 20 }

onMounted(() => window.addEventListener('scroll', handleScroll))
onUnmounted(() => window.removeEventListener('scroll', handleScroll))
</script>

<style scoped>
.navbar {
  position: sticky;
  top: 0;
  z-index: 1000;
  background: rgba(249, 244, 238, 0.95);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid transparent;
  transition: all var(--transition-base);
}

.navbar.scrolled {
  border-bottom-color: var(--color-border-light);
  box-shadow: var(--shadow-sm);
}

.navbar-inner {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  height: 70px;
}

.navbar-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  flex-shrink: 0;
}

.logo-img {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--color-primary);
}

.logo-text {
  font-family: var(--font-display);
  font-size: 1.4rem;
  font-weight: 700;
  color: var(--color-primary);
}

.navbar-nav {
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  flex-shrink: 0;
}

.navbar-nav a {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--color-text-secondary);
  padding: 6px 0;
  border-bottom: 2px solid transparent;
  transition: all var(--transition-fast);
}

.navbar-nav a:hover,
.navbar-nav a.router-link-active {
  color: var(--color-primary);
  border-bottom-color: var(--color-primary);
}

.navbar-search {
  flex: 1;
  display: flex;
  align-items: center;
  background: var(--color-bg-card);
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-pill);
  overflow: hidden;
  transition: border-color var(--transition-fast);
}

.navbar-search:focus-within { border-color: var(--color-primary); }

.search-input {
  flex: 1;
  padding: 8px 16px;
  border: none;
  background: transparent;
  font-family: var(--font-body);
  font-size: 0.9rem;
  outline: none;
  color: var(--color-text-primary);
}

.search-btn {
  padding: 8px 14px;
  background: transparent;
  border: none;
  cursor: pointer;
  font-size: 1rem;
}

.navbar-actions {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  flex-shrink: 0;
}

.action-btn {
  position: relative;
  font-size: 1.3rem;
  padding: 6px;
  color: var(--color-text-secondary);
  text-decoration: none;
  transition: color var(--transition-fast);
}

.action-btn:hover { color: var(--color-primary); }

.cart-badge {
  position: absolute;
  top: 0;
  right: 0;
  background: var(--color-accent);
  color: #fff;
  font-size: 0.65rem;
  font-weight: 700;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-menu { position: relative; }

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--color-primary);
  color: #fff;
  font-weight: 700;
  font-size: 0.85rem;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dropdown {
  position: absolute;
  right: 0;
  top: calc(100% + 8px);
  background: var(--color-bg-card);
  border: 1px solid var(--color-border-light);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  min-width: 180px;
  overflow: hidden;
}

.dropdown a,
.dropdown-logout {
  display: block;
  padding: 10px 16px;
  font-size: 0.9rem;
  color: var(--color-text-secondary);
  text-decoration: none;
  width: 100%;
  text-align: left;
  background: transparent;
  border: none;
  cursor: pointer;
  transition: background var(--transition-fast);
}

.dropdown a:hover,
.dropdown-logout:hover {
  background: var(--color-bg-muted);
  color: var(--color-primary);
}

.btn-sm { padding: 8px 18px; font-size: 0.85rem; }

.mobile-toggle {
  display: none;
  flex-direction: column;
  gap: 5px;
  padding: 8px;
  background: none;
  border: none;
  cursor: pointer;
}

.mobile-toggle span {
  display: block;
  width: 22px;
  height: 2px;
  background: var(--color-text-primary);
  border-radius: 2px;
}

.mobile-menu {
  display: none;
  padding: var(--space-md);
  border-top: 1px solid var(--color-border-light);
  background: var(--color-bg);
}

.mobile-menu a {
  display: block;
  padding: 10px 0;
  font-weight: 600;
  color: var(--color-text-secondary);
  border-bottom: 1px solid var(--color-border-light);
}

@media (max-width: 1024px) {
  .navbar-nav { display: none; }
  .navbar-search { max-width: 240px; }
}

@media (max-width: 768px) {
  .navbar-search { display: none; }
  .mobile-toggle { display: flex; }
  .mobile-menu   { display: flex; flex-direction: column; }
  .btn-ghost, .btn-primary { display: none; }
}
</style>
