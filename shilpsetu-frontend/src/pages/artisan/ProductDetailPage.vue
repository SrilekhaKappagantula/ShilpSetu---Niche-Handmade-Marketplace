<template>

<div class="container section">

  <div
    v-if="loading"
    class="card"
  >
    Loading...
  </div>

  <div
    v-else
    class="card detail-card"
  >

    <div class="detail-grid">

      <div>

        <router-link
            :to="`/artisan/products/${product.id}`"
            >
            <img
                :src="product.image_url || defaultImage"
                class="product-image"
            />
            </router-link>

      </div>

      <div>

        <h1>
          {{ product.name }}
        </h1>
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
            Stock:
            {{ product.stock }}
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

        <h3>Description</h3>

        <p>
          {{ product.description }}
        </p>

        <div class="buttons">

          <router-link
            :to="
              `/artisan/products/edit/${product.id}`
            "
            class="btn btn-primary"
          >
            Edit Product
          </router-link>

          <router-link
            to="/artisan/products"
            class="btn btn-outline"
          >
            Back to Products
          </router-link>

        </div>

      </div>

    </div>

  </div>

</div>

</template>

<script setup>
import {
  ref,
  onMounted
} from 'vue'

import {
  useRoute
} from 'vue-router'

import api from '@/services/api'

const route = useRoute()

const loading = ref(true)

const defaultImage =
'https://via.placeholder.com/600'

const product = ref({})

const loadProduct =
async () => {

  try {

    const res =
      await api.get(
        `/artisan/products/${route.params.id}`
      )

    product.value =
      res.data.product

  } catch(error) {

    console.error(error)

  } finally {

    loading.value = false

  }
}

onMounted(loadProduct)
</script>

<style scoped>

.detail-card{
  padding:2rem;
}

.detail-grid{
  display:grid;
  grid-template-columns:
    1fr 1fr;
  gap:2rem;
}

.product-image{
  width:100%;
  border-radius:12px;
  object-fit:cover;
}

.price{
  font-size:2rem;
  font-weight:700;
  color:var(--color-primary);
  margin:1rem 0;
}

.badges{
  display:flex;
  gap:.5rem;
  margin-bottom:1rem;
}

.buttons{
  display:flex;
  gap:1rem;
  margin-top:2rem;
}

@media(max-width:768px){

  .detail-grid{
    grid-template-columns:1fr;
  }

}
</style>