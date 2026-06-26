<template>

<div class="container section">

  <div class="page-header">


<div>

  <h1 style="color:brown">
    Meet Our Artisans
  </h1>

  <p>
    Discover talented craftsmen preserving
    India's rich artistic heritage.
  </p>

</div>


  </div>

  <div class="filters">


<input
  v-model="specialization"
  class="input"
  placeholder="Search craft..."
>

<input
  v-model="location"
  class="input"
  placeholder="Location..."
>

<button
  class="btn btn-primary"
  @click="fetchArtisans"
>
  Search
</button>


  </div>

  <div
    v-if="loading"
    class="card loading-card"
  >
    Loading artisans...
  </div>

  <div
    v-else
    class="grid-3 artisans-grid"
  >


<div
  v-for="artisan in artisans"
  :key="artisan.id"
  class="card artisan-card"
>

  <img
    :src="
      artisan.profile_image ||
      defaultImage
    "
    class="artisan-image"
  >

  <div class="artisan-content">

    <h3>
      {{ artisan.name }}
    </h3>

    <span
      v-if="artisan.verified"
      class="badge badge-verified"
    >
      ✓ Verified
    </span>

    <p class="craft">
      {{ artisan.specialization }}
    </p>

    <div class="badges">

      <span
        class="badge badge-primary"
      >
        📍 {{ artisan.location }}
      </span>

      <span
        class="badge badge-gold"
      >
        {{ artisan.years_experience }}
        Years
      </span>

    </div>

    <p class="bio">
      {{ artisan.bio }}
    </p>

    <p class="product-count">
      {{ artisan.product_count }}
      Products
    </p>

    <router-link
      :to="`/artisan/${artisan.id}`"
      class="btn btn-primary"
    >
      Visit Store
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

import api from "@/services/api"

const artisans = ref([])
const loading = ref(false)

const specialization = ref("")
const location = ref("")

const defaultImage =
"https://via.placeholder.com/600"

const fetchArtisans =
async () => {

  loading.value = true

  try {

    const res =
      await api.get(
        "/artisans",
        {
          params: {
            specialization:
              specialization.value,
            location:
              location.value
          }
        }
      )

    artisans.value =
      res.data.data

  } catch(error) {

    console.error(error)

  } finally {

    loading.value = false
  }
}

onMounted(fetchArtisans)

</script>

<style scoped>

.page-header{
  margin-bottom:2rem;
}

.filters{
  display:flex;
  gap:1rem;
  margin-bottom:2rem;
}

.artisan-card{
  overflow:hidden;
}

.artisan-image{
  width:100%;
  height:250px;
  object-fit:cover;
}

.artisan-content{
  padding:1rem;
}

.craft{
  color:var(--color-accent);
  font-weight:700;
}

.bio{
  margin:1rem 0;
  min-height:70px;
}

.product-count{
  font-weight:700;
  color:var(--color-primary);
  margin-bottom:1rem;
}

.badges{
  display:flex;
  gap:.5rem;
  margin:1rem 0;
  flex-wrap:wrap;
}

@media(max-width:768px){

  .filters{
    flex-direction:column;
  }

}

</style>
