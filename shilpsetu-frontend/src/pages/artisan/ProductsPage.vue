<template>

<div class="container section">

  <div class="page-header">

    <div>
      <h1>My Products</h1>
      <p>Manage your handcrafted creations</p>
    </div>

    <router-link
      to="/artisan/dashboard"
      class="btn btn-primary"
    >
      Back to Dashboard
    </router-link>

    <router-link
      to="/artisan/products/add"
      class="btn btn-primary"
    >
      Add Product
    </router-link>

  </div>

  <input
    v-model="search"
    class="input"
    placeholder="Search products..."
  />

  <div class="grid-3 products-grid">

    <div
      v-for="product in filteredProducts"
      :key="product.id"
      class="card"
    >

      <router-link
            :to="`/artisan/products/${product.id}`"
            >
            <img
                :src="product.image_url || defaultImage"
                class="product-image"
            />
            </router-link>

      <div class="product-content">

        <h3>{{ product.name }}</h3>
        <span
          class="badge badge-accent category-badge"
        >
          {{ product.category_name }}
        </span>

        <p class="price">
          ₹{{ product.price }}
        </p>

        <div class="badges">

          <span
            class="badge badge-primary"
          >
            Stock: {{ product.stock }}
          </span>

          <span
            class="badge"
            :class="
              product.is_active
                ? 'badge-verified'
                : 'badge-accent'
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

          <router-link
            :to="`/artisan/products/${product.id}`"
            class="btn btn-primary"
          >
            View
          </router-link>

          <router-link
            :to="`/artisan/products/edit/${product.id}`"
            class="btn btn-outline"
          >
            Edit
          </router-link>

          <button
            class="btn btn-accent"
            @click="deleteProduct(product.id)"
          >
            Delete
          </button>

        </div>
      </div>

    </div>

  </div>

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

const fetchProducts = async () => {

  const res =
    await api.get('/artisan/products/')

  products.value =
    res.data.products
}

const deleteProduct = async id => {

  if(
    !confirm(
      'Delete this product?'
    )
  ) return

  await api.delete(
    `/artisan/products/${id}`
  )

  fetchProducts()
}

const filteredProducts =
computed(() =>
  products.value.filter(
    p =>
      p.name
        .toLowerCase()
        .includes(
          search.value
            .toLowerCase()
        )
  )
)

onMounted(fetchProducts)
</script>

<style scoped>
.page-header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:2rem;
}

.products-grid{
  margin-top:2rem;
}

.product-image{
  height:220px;
  width:100%;
  object-fit:cover;
}

.product-content{
  padding:1rem;
}

.price{
  color:var(--color-primary);
  font-weight:700;
  font-size:1.2rem;
}

.badges{
  display:flex;
  gap:.5rem;
  margin:1rem 0;
}

.actions{
  display:flex;
  gap:.75rem;
}
.product-link{
  color: inherit;
  text-decoration: none;
}

.product-link:hover{
  color: var(--color-primary);
}

.product-image{
  cursor: pointer;
  transition: transform 0.3s ease;
}

.product-image:hover{
  transform: scale(1.03);
}
.product-title{
  margin-bottom:.5rem;
}

.category-badge{
  display:inline-block;
  margin-bottom:1rem;
}
</style>