<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

import {
  getWishlist,
  removeFromWishlist
} from '@/services/wishlistService'

const router = useRouter()

const items = ref([])
const loading = ref(true)

async function loadWishlist() {

  try {

    const res =
      await getWishlist()

    items.value =
      res.data

  }

  catch (err) {

    console.error(err)

  }

  finally {

    loading.value =
      false

  }

}

async function removeItem(
  id
) {

  try {

    await removeFromWishlist(id)

    items.value =
      items.value.filter(
        item => item.id !== id
      )

  }

  catch (err) {

    console.error(err)

  }

}

function viewProduct(
  productId
) {

  router.push(
    `/products/${productId}`
  )

}

onMounted(
  loadWishlist
)
</script>

<template>

<div class="wishlist-page">

  <div class="page-header">

    <h1>
      ❤️ My Wishlist
    </h1>

    <p>
      Save your favourite handcrafted treasures.
    </p>

  </div>

  <div
    v-if="loading"
    class="loading-state"
  >
    Loading wishlist...
  </div>

  <div
    v-else-if="items.length === 0"
    class="empty-state"
  >

    <div class="empty-icon">
      ❤️
    </div>

    <h2>
      Your Wishlist is Empty
    </h2>

    <p>
      Discover beautiful handmade products
      and save them here.
    </p>

    <router-link
      to="/products"
      class="browse-btn"
    >
      Browse Products
    </router-link>

  </div>

  <div
    v-else
    class="wishlist-grid"
  >

    <div

      v-for="item in items"

      :key="item.id"

      class="wishlist-card"

      @click="
        viewProduct(item.id)
      "

    >

      <img

        :src="
          item.image_url ||
          '/placeholder-product.jpg'
        "

        class="product-image"

      >

      <div class="card-content">

        <h3>
          {{ item.name }}
        </h3>

        <p class="price">
          ₹{{ item.price }}
        </p>

        <span
          class="stock-badge"
        >
          {{ item.stock }}
          in stock
        </span>

      </div>

      <button

        class="remove-btn"

        @click.stop="
          removeItem(item.id)
        "

      >

        Remove

      </button>

    </div>

  </div>

</div>

</template>

<style scoped>

.wishlist-page {

  padding: 2rem;

  max-width: 1300px;

  margin: auto;

}

.page-header {

  text-align: center;

  margin-bottom: 2rem;

}

.page-header h1 {

  color: #8B4513;

  margin-bottom: .5rem;

}

.page-header p {

  color: #666;

}

.loading-state {

  text-align: center;

  padding: 3rem;

}

.empty-state {

  text-align: center;

  padding: 5rem 1rem;

}

.empty-icon {

  font-size: 5rem;

  margin-bottom: 1rem;

}

.browse-btn {

  display: inline-block;

  margin-top: 1rem;

  background: #C05A2A;

  color: white;

  padding: .8rem 1.5rem;

  border-radius: 10px;

  text-decoration: none;

}

.wishlist-grid {

  display: grid;

  grid-template-columns:
    repeat(
      auto-fill,
      minmax(260px,1fr)
    );

  gap: 1.5rem;

}

.wishlist-card {

  background: white;

  border-radius: 16px;

  overflow: hidden;

  cursor: pointer;

  transition: .3s;

  box-shadow:
    0 4px 14px
    rgba(0,0,0,.08);

}

.wishlist-card:hover {

  transform:
    translateY(-5px);

}

.product-image {

  width: 100%;

  height: 220px;

  object-fit: cover;

}

.card-content {

  padding: 1rem;

}

.card-content h3 {

  color: #333;

  margin-bottom: .5rem;

}

.price {

  color: #C05A2A;

  font-size: 1.1rem;

  font-weight: 600;

  margin-bottom: .8rem;

}

.stock-badge {

  background: #F5E6D8;

  color: #8B4513;

  padding: .35rem .8rem;

  border-radius: 20px;

  font-size: .85rem;

}

.remove-btn {

  width: calc(100% - 2rem);

  margin: 0 1rem 1rem;

  border: none;

  background: #B22222;

  color: white;

  padding: .8rem;

  border-radius: 10px;

  cursor: pointer;

}

.remove-btn:hover {

  opacity: .9;

}

@media(max-width:768px){

  .wishlist-page {

    padding: 1rem;

  }

}
</style>