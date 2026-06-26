<template>

<div class="dashboard-page">

  <!-- HERO -->

  <section class="hero">

    <div class="hero-bg-pattern"></div>

    <div class="container hero-content">

      <div>

        <div class="hero-eyebrow">

          <span
            class="badge badge-primary"
          >
            Platform Administration
          </span>

        </div>

        <h1 class="hero-title">

          Welcome Admin

        </h1>

        <p class="hero-desc">

          Monitor users, products,
          categories and platform
          activity.

        </p>

      </div>

    </div>

  </section>

  <!-- STATS -->

  <section class="stats-strip">

    <div class="container stats-grid">

      <div class="stat-item">

        <span class="stat-icon">
          👥
        </span>

        <div>

          <strong class="stat-value">
            {{ dashboard.stats?.users || 0 }}
          </strong>

          <span class="stat-label">
            Users
          </span>

        </div>

      </div>

      <div class="stat-item">

        <span class="stat-icon">
          🎨
        </span>

        <div>

          <strong class="stat-value">
            {{ dashboard.stats?.artisans || 0 }}
          </strong>

          <span class="stat-label">
            Artisans
          </span>

        </div>

      </div>

      <div class="stat-item">

        <span class="stat-icon">
          📦
        </span>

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

        <span class="stat-icon">
          🛒
        </span>

        <div>

          <strong class="stat-value">
            {{ dashboard.stats?.orders || 0 }}
          </strong>

          <span class="stat-label">
            Orders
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
            Manage the platform
          </p>

        </div>

      </div>

      <div class="grid-4">

        <router-link
          to="/admin/users"
          class="card action-card"
        >
          <h3>👥 Users</h3>
          <p>Manage users</p>
        </router-link>

        <router-link
          to="/admin/products"
          class="card action-card"
        >
          <h3>📦 Products</h3>
          <p>Manage products</p>
        </router-link>

        <router-link
          to="/admin/orders"
          class="card action-card"
        >
          <h3>🛒 Orders</h3>
          <p>View orders</p>
        </router-link>

        <router-link
          to="/admin/categories"
          class="card action-card"
        >
          <h3>🏷 Categories</h3>
          <p>Manage categories</p>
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

      </div>

      <div class="grid-3">

        <div
          v-for="product in dashboard.recent_products"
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

            <h3>
              {{ product.name }}
            </h3>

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

  <!-- RECENT ORDERS -->

  <section class="section">

    <div class="container">

      <div class="section-header">

        <h2 class="section-title">
          Recent Orders
        </h2>

      </div>

      <div class="card">

        <table class="table">

          <thead>

            <tr>

              <th>ID</th>
              <th>Status</th>
              <th>Payment</th>
              <th>Total</th>

            </tr>

          </thead>

          <tbody>

            <tr
              v-for="order in dashboard.recent_orders"
              :key="order.id"
            >

              <td>
                #{{ order.id }}
              </td>

              <td>
                {{ order.status }}
              </td>

              <td>
                {{ order.payment_status }}
              </td>

              <td>
                ₹{{ order.total_amount }}
              </td>

            </tr>

          </tbody>

        </table>

      </div>

    </div>

  </section>

</div>

</template>

<script setup>

import {
  ref,
  onMounted
} from 'vue'

import api from '@/services/api'

const dashboard = ref({})

const defaultImage =
'https://via.placeholder.com/400'

const loadDashboard =
async () => {

  const res =
    await api.get(
      '/admin/dashboard'
    )

  dashboard.value =
    res.data
}

onMounted(
  loadDashboard
)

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

.table{
  width:100%;
}

.table th,
.table td{
  padding:1rem;
  text-align:left;
}

</style>