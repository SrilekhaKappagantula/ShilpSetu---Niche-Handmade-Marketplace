<template>

<div class="page">

  <div class="page-header">

    <div>
      <h1>📦 Manage Products</h1>
      <p>
        Monitor all marketplace products
      </p>
    </div>

  </div>

  <!-- Stats -->

  <div class="stats-grid">

    <div class="stat-card">
      <h2>{{ products.length }}</h2>
      <p>Total Products</p>
    </div>

    <div class="stat-card">
      <h2>{{ activeCount }}</h2>
      <p>Active</p>
    </div>

    <div class="stat-card">
      <h2>{{ inactiveCount }}</h2>
      <p>Inactive</p>
    </div>

  </div>

  <!-- Search -->

  <div class="card search-card">

    <input
      v-model="search"
      class="input"
      placeholder="Search products..."
    >

  </div>

  <!-- Products -->

  <div class="grid-3">

    <div
      v-for="product in filteredProducts"
      :key="product.id"
      class="card product-card"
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

        <p class="category">
          {{ product.category }}
        </p>

        <p>
          By
          <strong>
            {{ product.artisan_name }}
          </strong>
        </p>

        <h4>
          ₹{{ product.price }}
        </h4>

        <div class="badges">

          <span
            class="badge badge-primary"
          >
            Stock:
            {{ product.stock }}
          </span>

          <span
            :class="
              product.is_active
              ? 'badge badge-success'
              : 'badge badge-danger'
            "
          >
            {{
              product.is_active
              ? 'Active'
              : 'Inactive'
            }}
          </span>

        </div>

        <div class="actions">

          <button
            class="btn btn-outline"
            @click="
              toggleStatus(product.id)
            "
          >
            {{
              product.is_active
              ? 'Disable'
              : 'Enable'
            }}
          </button>

          <button
            class="btn btn-danger"
            @click="
              removeProduct(product.id)
            "
          >
            Delete
          </button>

        </div>

      </div>

    </div>

  </div>
  <router-link
    to="/admin/dashboard"
    class="btn btn-primary"
  >
    Back to Dashboard
  </router-link>

</div>

</template>

<script setup>

import {
  ref,
  computed,
  onMounted
} from 'vue'

import api from '@/services/api'

const products = ref([])

const search = ref('')

const defaultImage =
'https://via.placeholder.com/400'

const loadProducts =
async () => {

  const res =
    await api.get(
      '/admin/products/'
    )

  products.value =
    res.data
}

const removeProduct =
async (id) => {

  if(
    !confirm(
      'Delete this product?'
    )
  ) return

  await api.delete(
    `/admin/products/${id}`
  )

  loadProducts()
}

const toggleStatus =
async (id) => {

  await api.put(
    `/admin/products/${id}/toggle`
  )

  loadProducts()
}

const filteredProducts =
computed(() => {

  return products.value.filter(
    p =>
      p.name
      .toLowerCase()
      .includes(
        search.value.toLowerCase()
      )
  )

})

const activeCount =
computed(() =>
  products.value.filter(
    p => p.is_active
  ).length
)

const inactiveCount =
computed(() =>
  products.value.filter(
    p => !p.is_active
  ).length
)

onMounted(loadProducts)

</script>

<style scoped>

.stats-grid{
  display:grid;
  grid-template-columns:
  repeat(auto-fit,minmax(220px,1fr));
  gap:1rem;
  margin-bottom:2rem;
}

.stat-card{
  background:white;
  border-radius:16px;
  padding:1.5rem;
  text-align:center;
  box-shadow:
  0 4px 15px rgba(0,0,0,.08);
}

.search-card{
  margin-bottom:2rem;
}

.product-card{
  overflow:hidden;
}

.product-image{
  width:100%;
  height:220px;
  object-fit:cover;
}

.product-body{
  padding:1rem;
}

.category{
  color:#777;
  font-size:.9rem;
}

.badges{
  display:flex;
  gap:.5rem;
  margin:1rem 0;
}

.actions{
  display:flex;
  gap:.5rem;
}

.actions button{
  flex:1;
}

</style>