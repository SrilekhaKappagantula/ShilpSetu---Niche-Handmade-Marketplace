<template>
  <div class="products-page">

    <!-- Header -->
    <div class="products-header">
      <h1>Discover Artisan Products</h1>
      <p class="subtitle">
        Support local artisans and explore handcrafted creations
      </p>
    </div>

    <!-- Filters -->
    <div class="filters-section">

      <div class="search-bar">
        <input
          v-model="search"
          type="text"
          placeholder="Search products..."
        />
      </div>

      <div class="filter-controls">

        <div class="filter-group">
          <label>Category</label>

          <select v-model="selectedCategory">
            <option value="">All Categories</option>

            <option
              v-for="cat in categories"
              :key="cat.id"
              :value="cat.id"
            >
              {{ cat.name }}
            </option>

          </select>
        </div>

      </div>

    </div>

    <!-- Loading -->
    <div v-if="loading" class="loading">
      Loading products...
    </div>

    <!-- Products -->
    <div v-else class="products-grid">

      <div
        v-for="product in filteredProducts"
        :key="product.id"
        class="product-card"
      >

        <router-link :to="`/products/${product.id}`">
          <img
            :src="product.image_url || defaultImage"
            class="product-image"
          />
        </router-link>

        <div class="product-content">

          <div class="top-row">
            <h3>{{ product.name }}</h3>

            <span class="price">
              ₹{{ product.price }}
            </span>
          </div>

          <span class="category-badge">
            {{ product.category_name || 'Uncategorized' }}
          </span>

          <p class="description">
            {{
              product.description
                ? product.description.slice(0, 80)
                : 'No description'
            }}
          </p>

          <!-- ✅ FIXED ARTISAN (backend uses artisan_name only) -->
          <div class="artisan">

            <div>

              <strong>
                {{ product.artisan_name || 'Artisan' }}
              </strong>

            </div>

          </div>

          <div class="stock-row">

            <span v-if="product.stock > 0" class="stock">
              Stock: {{ product.stock }}
            </span>

            <span v-else class="out-stock">
              Out of Stock
            </span>

          </div>

          <div class="actions">

            <router-link
              :to="`/products/${product.id}`"
              class="btn-outline"
            >
              View
            </router-link>

          </div>
          <button
            class="wishlist-btn"
            @click.stop="
              handleWishlist(product.id)
            "
          >
            🤍
          </button>

        </div>

      </div>

      <div v-if="!filteredProducts.length" class="empty">
        No products found.
      </div>

    </div>

  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue"
import api from "@/services/api"
import axios from "axios"

const loading = ref(false)

const products = ref([])
const categories = ref([])

const search = ref("")
const selectedCategory = ref("")

const defaultImage =
  "https://via.placeholder.com/400x300"

/* ---------------------------
   LOAD PRODUCTS (FIXED)
---------------------------- */
const loadProducts = async () => {
  try {
    loading.value = true

    const params = {}

    if (selectedCategory.value) {
      params.category_id = selectedCategory.value
    }

    const res = await api.get("/products/", { params })

    // ✅ backend returns ARRAY directly
    products.value = res.data || []

  } catch (err) {
    console.error(err)
    products.value = []
  } finally {
    loading.value = false
  }
}

/* ---------------------------
   LOAD CATEGORIES
---------------------------- */
const loadCategories = async () => {
  try {
    const res = await api.get("/categories/")
    categories.value = res.data || []
  } catch (err) {
    console.error(err)
    categories.value = []
  }
}

/* ---------------------------
   SEARCH FILTER (CLIENT SIDE)
---------------------------- */
const filteredProducts = computed(() => {
  return products.value.filter(product => {
    const matchesSearch =
      product.name
        ?.toLowerCase()
        .includes(search.value.toLowerCase())

    return matchesSearch
  })
})

/* ---------------------------
   ADD TO CART
---------------------------- */
const addToCart = async (productId) => {
  try {
    await api.post("/buyer/cart", {
      product_id: productId,
      quantity: 1
    })

    alert("Added to cart")
  } catch (err) {
    console.error(err)
    alert("Failed to add to cart")
  }
}

import {
  addToWishlist
} from '@/services/wishlistService'

async function handleWishlist(
  productId
) {

  try {

    await addToWishlist(
      productId
    )

    alert(
      'Added to Wishlist ❤️'
    )

  } catch (err) {

    console.error(err)

  }

}

onMounted(async () => {
  await loadCategories()
  await loadProducts()
})
</script>

<style scoped>
/* ✅ unchanged UI exactly as yours */
.products-page{
  padding:2rem;
  background:#f8f6f3;
  min-height:100vh;
}

.products-header{
  text-align:center;
  margin-bottom:2rem;
}

.products-header h1{
  color:#6b4423;
}

.subtitle{
  color:#666;
}
.wishlist-btn {

  width: 42px;

  height: 42px;

  border: none;

  border-radius: 50%;

  cursor: pointer;

  background: white;

  box-shadow:
    0 2px 10px
    rgba(0,0,0,.1);

  transition: .3s;
}

.wishlist-btn:hover {

  transform: scale(1.1);

}

.filters-section{
  background:white;
  padding:1.5rem;
  border-radius:16px;
  margin-bottom:2rem;
  box-shadow:0 4px 12px rgba(0,0,0,.08);
}

.search-bar input,
.filter-group select{
  width:100%;
  padding:.8rem;
  border:1px solid #ddd;
  border-radius:10px;
}

.filter-group{
  margin-top:1rem;
}

.products-grid{
  display:grid;
  grid-template-columns:repeat(auto-fill,minmax(280px,1fr));
  gap:1.5rem;
}

.product-card{
  background:white;
  border-radius:18px;
  overflow:hidden;
  box-shadow:0 6px 16px rgba(0,0,0,.08);
  transition:.3s;
}

.product-card:hover{
  transform:translateY(-5px);
}

.product-image{
  width:100%;
  height:220px;
  object-fit:cover;
}

.product-content{
  padding:1rem;
}

.top-row{
  display:flex;
  justify-content:space-between;
  gap:1rem;
}

.price{
  color:#8b5a3c;
  font-weight:700;
}

.category-badge{
  display:inline-block;
  margin-top:.5rem;
  padding:.35rem .75rem;
  border-radius:20px;
  background:#efe6df;
  color:#6b4423;
  font-size:.8rem;
}

.description{
  margin:1rem 0;
  color:#666;
}

.artisan{
  display:flex;
  align-items:center;
  gap:.75rem;
}

.stock-row{
  margin:1rem 0;
}

.stock{
  color:green;
}

.out-stock{
  color:red;
}

.actions{
  display:flex;
  gap:.75rem;
}

.btn-primary{
  flex:1;
  border:none;
  background:#8b5a3c;
  color:white;
  padding:.7rem;
  border-radius:10px;
  cursor:pointer;
}

.btn-outline{
  text-decoration:none;
  border:1px solid #8b5a3c;
  color:#8b5a3c;
  padding:.7rem 1rem;
  border-radius:10px;
}

.loading,
.empty{
  text-align:center;
  padding:3rem;
}
</style>