<template>

<div class="container section">

  <div
    v-if="artisan"
    class="card artisan-banner"
  >


<img
  :src="
    artisan.profile_image ||
    defaultImage
  "
  class="banner-image"
>

<div class="banner-content">

  <h1>
    {{ artisan.name }}
  </h1>

  <div class="badges">

    <span
      v-if="artisan.verified"
      class="badge badge-verified"
    >
      ✓ Verified
    </span>

    <span
      class="badge badge-primary"
    >
      📍 {{ artisan.location }}
    </span>

    <span
      class="badge badge-gold"
    >
      {{ artisan.years_experience }}
      Years Experience
    </span>

  </div>

  <p class="specialization">
    {{ artisan.specialization }}
  </p>

  <p>
    {{ artisan.bio }}
  </p>

</div>


  </div>

  <div
    v-if="
      artisan &&
      artisan.stories &&
      artisan.stories.length
    "
  >


<div class="divider">
  Artisan Journey
</div>

<div
  v-for="story in artisan.stories"
  :key="story.id"
  class="card story-card"
>

  <img
    v-if="story.image_url"
    :src="story.image_url"
    class="story-image"
  >

  <div class="story-content">

    <h3>
      {{ story.title }}
    </h3>

    <p>
      {{ story.story }}
    </p>

  </div>

</div>


  </div>

  <div class="divider">


Products by
{{ artisan?.name }}


  </div>

  <div class="grid-3">


<div
  v-for="product in products"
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

  <div class="product-content">

    <h3>
      {{ product.name }}
    </h3>

    <span
      class="badge badge-accent"
    >
      {{ product.category_name }}
    </span>

    <p class="price">
      ₹{{ product.price }}
    </p>

    <router-link
      :to="`/products/${product.id}`"
      class="btn btn-outline"
    >
      View Product
    </router-link>

  </div>

</div>


  </div>

</div>

</template>

<script setup>

import {
  ref,
  onMounted
} from "vue"

import {
  useRoute
} from "vue-router"

import api from "@/services/api"

const route = useRoute()

const artisan = ref(null)

const products = ref([])

const defaultImage =
"https://via.placeholder.com/600"

const loadData =
async () => {

  const artisanRes =
    await api.get(
      `/artisans/${route.params.id}`
    )

  artisan.value =
    artisanRes.data.data

  const productRes =
    await api.get(
      `/artisans/${route.params.id}/products`
    )

  products.value =
    productRes.data.data
}

onMounted(loadData)

</script>

<style scoped>

.artisan-banner{
  display:grid;
  grid-template-columns:
    350px 1fr;
  overflow:hidden;
  margin-bottom:2rem;
}

.banner-image{
  width:100%;
  height:100%;
  object-fit:cover;
}

.banner-content{
  padding:2rem;
}

.specialization{
  color:var(--color-accent);
  font-weight:700;
  margin:1rem 0;
}

.badges{
  display:flex;
  gap:.5rem;
  flex-wrap:wrap;
  margin:1rem 0;
}

.story-card{
  margin-bottom:1rem;
}

.story-image{
  width:100%;
  max-height:300px;
  object-fit:cover;
}

.story-content{
  padding:1rem;
}

.product-image{
  width:100%;
  height:220px;
  object-fit:cover;
}

.product-content{
  padding:1rem;
}

.price{
  color:var(--color-primary);
  font-size:1.3rem;
  font-weight:700;
  margin:1rem 0;
}

@media(max-width:768px){

  .artisan-banner{
    grid-template-columns:1fr;
  }

}

</style>
