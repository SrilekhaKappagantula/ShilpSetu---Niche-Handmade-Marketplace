<template>

<div class="dashboard-page">


  <!-- HERO -->

  <section class="hero">

    <div class="hero-bg-pattern"></div>

    <div class="container hero-content">

      <div>

        <div class="hero-eyebrow">
          <span class="badge badge-primary">
            Artisan Workspace
          </span>
        </div>

        <h1 class="hero-title">
          Welcome Back,
          <span class="text-accent">
            {{ dashboard.artisan?.name }}
          </span>
        </h1>
        <h4 class="hero-desc">

          Manage your handmade products,
          track orders and grow your craft
          business.

        </h4>
        <br>

        <div class="hero-cta">

          <router-link
            to="/artisan/products"
            class="btn btn-primary btn-lg"
          >
            Manage Products
          </router-link>

          <router-link
            to="/artisan/profile"
            class="btn btn-outline btn-lg"
          >
            Edit Profile
          </router-link>

        </div>

      </div>
<br>
      <div class="hero-visual">

        <div class="hero-logo-wrap">

          <img
            :src="
              dashboard.artisan
                ?.profile_image ||
              defaultImage
            "
            class="hero-logo"
          >

          <div class="hero-ring hero-ring-1"></div>
          <div class="hero-ring hero-ring-2"></div>

        </div>

      </div>

    </div>

  </section>

  <!-- STATS -->

  <section class="stats-strip">

    <div class="container stats-grid">

      <div class="stat-item">
        <span class="stat-icon">📦</span>

        <div>
          <strong class="stat-value">
            {{ dashboard.stats?.products || 0 }}
          </strong>

          <span class="stat-label">
            Products
          </span>
        </div>
      </div>

      <div class="stat-item">
        <span class="stat-icon">🛒</span>

        <div>
          <strong class="stat-value">
            {{ dashboard.stats?.orders || 0 }}
          </strong>

          <span class="stat-label">
            Orders
          </span>
        </div>
      </div>

      <div class="stat-item">
        <span class="stat-icon">💰</span>

        <div>
          <strong class="stat-value">
            ₹{{ dashboard.stats?.revenue || 0 }}
          </strong>

          <span class="stat-label">
            Revenue
          </span>
        </div>
      </div>

      <div class="stat-item">
        <span class="stat-icon">⭐</span>

        <div>
          <strong class="stat-value">
            {{ dashboard.stats?.rating || 0 }}
          </strong>

          <span class="stat-label">
            Rating
          </span>
        </div>
      </div>

    </div>

  </section>

  <!-- QUICK ACTIONS -->

  <section class="section">

    <div class="container">

      <div class="section-header">

        <div>
          <h2 class="section-title">
            Quick Actions
          </h2>

          <p class="section-subtitle">
            Everything you need to run
            your store
          </p>
        </div>

      </div>

      <div class="grid-4">

        <router-link
          to="/artisan/products"
          class="card action-card"
        >
          <h3>📦 Products</h3>
          <p>Manage listings</p>
        </router-link>

        <router-link
          to="/artisan/products/add"
          class="card action-card"
        >
          <h3>➕ Add Product</h3>
          <p>Create new listing</p>
        </router-link>

        <router-link
          to="/artisan/profile"
          class="card action-card"
        >
          <h3>👤 Profile</h3>
          <p>Update details</p>
        </router-link>

        <router-link
          to="/artisan/stories"
          class="card action-card"
        >
          <h3>🎥 Stories</h3>
          <p>Tell your journey</p>
        </router-link>

        <router-link
          to="/artisan/orders"
          class="card action-card"
        >
          <h3>🛒 Orders</h3>
          <p>Manage orders</p>
        </router-link>


      </div>

    </div>

  </section>

  <!-- RECENT PRODUCTS -->

  <section class="section section-muted">

    <div class="container">

      <div class="section-header">

        <h2 class="section-title">
          Recent Products
        </h2>

        <router-link
          to="/artisan/products"
          class="btn btn-outline"
        >
          View All
        </router-link>

      </div>

      <div class="grid-3">

        <div
          v-for="product in dashboard.products"
          :key="product.id"
          class="card"
        >

          <img
            :src="
              product.image_url ||
              defaultImage
            "
            class="product-image"
          >

          <div class="product-body">

            <h3>{{ product.name }}</h3>

            <p>
              ₹{{ product.price }}
            </p>

            <span
              class="badge badge-primary"
            >
              Stock:
              {{ product.stock }}
            </span>

          </div>

        </div>

      </div>

    </div>

  </section>

  <Footer />

</div>

</template>

<script setup>
import { ref,onMounted } from 'vue'
import api from '@/services/api'

import Navbar from '@/components/common/Navbar.vue'
import Footer from '@/components/common/Footer.vue'

const dashboard = ref({})

const defaultImage =
'https://via.placeholder.com/400'

const loadDashboard =
async () => {

  const res =
    await api.get(
      '/artisan/dashboard/'
    )

  dashboard.value = res.data
}

onMounted(loadDashboard)
</script>

<style scoped>

.action-card{
  text-decoration:none;
  color:inherit;
  transition:.3s;
}

.action-card:hover{
  transform:translateY(-5px);
}

.product-image{
  width:100%;
  height:220px;
  object-fit:cover;
}

.product-body{
  padding:1rem;
}

</style>