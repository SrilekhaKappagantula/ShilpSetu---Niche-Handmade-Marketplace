<template>

<div class="page">

  <div class="page-header">

    <div>

      <h1>
        🏷 Manage Categories
      </h1>

      <p>
        Organize products across the marketplace
      </p>

    </div>

  </div>

  <!-- Stats -->

  <div class="stats-grid">

    <div class="stat-card">

      <h2>
        {{ categories.length }}
      </h2>

      <p>
        Total Categories
      </p>

    </div>

  </div>

  <!-- Add Category -->

      <router-link
  to="/admin/categories/add"
  class="btn btn-primary"
>
  + Add Category
</router-link>

  </div>

  <!-- Categories -->

  <div class="grid-4">

    <div
      v-for="cat in categories"
      :key="cat.id"
      class="card category-card"
    >

      <img
        :src="
          cat.image_url ||
          defaultImage
        "
        class="category-image"
      >

      <h3>
        {{ cat.name }}
      </h3>

      <button
        class="btn btn-danger"
        @click="
          deleteCategory(cat.id)
        "
      >
        Delete
      </button>

    </div>

  </div>


</template>

<script setup>

import {
  ref,
  onMounted
} from 'vue'

import api from '@/services/api'

const categories = ref([])

const defaultImage =
'https://via.placeholder.com/400'

const form = ref({
  name: '',
  image_url: ''
})

const loadCategories =
async () => {

  const res =
    await api.get(
      '/admin/categories/'
    )

  categories.value =
    res.data
}

const addCategory =
async () => {

  await api.post(
    '/admin/categories/',
    form.value
  )

  form.value = {
    name: '',
    image_url: ''
  }

  loadCategories()
}

const deleteCategory =
async (id) => {

  if(
    !confirm(
      'Delete this category?'
    )
  ) return

  await api.delete(
    `/admin/categories/${id}`
  )

  loadCategories()
}

onMounted(
  loadCategories
)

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
  padding:1.5rem;
  border-radius:16px;
  text-align:center;
  box-shadow:
  0 4px 15px rgba(0,0,0,.08);
}

.form-card{
  margin-bottom:2rem;
}

.form-inline{
  display:flex;
  gap:1rem;
  flex-wrap:wrap;
}

.form-inline .input{
  flex:1;
}

.category-card{
  text-align:center;
}

.category-image{
  width:100%;
  height:180px;
  object-fit:cover;
  border-radius:12px;
  margin-bottom:1rem;
}

</style>