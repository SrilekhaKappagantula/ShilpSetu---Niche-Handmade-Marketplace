<template>

<div class="container section">

  <div class="card form-card">

    <h1>Edit Product</h1>

    <form
      @submit.prevent="save"
      class="form"
    >
      <div class="form-group">

  <label>
    Category
  </label>

  <select
    v-model="product.category_id"
    class="input"
    required
  >

    <option
      disabled
      value=""
    >
      Select Category
    </option>

    <option
      v-for="cat in categories"
      :key="cat.id"
      :value="cat.id"
    >
      {{ cat.name }}
    </option>

  </select>

</div>

      <input
        v-model="product.name"
        class="input"
      />

      <textarea
        v-model="product.description"
        class="input"
        rows="5"
      />

      <input
        type="number"
        v-model="product.price"
        class="input"
      />

      <input
        type="number"
        v-model="product.stock"
        class="input"
      />

      <input
        v-model="product.image_url"
        class="input"
      />

      <label>

        <input
          type="checkbox"
          v-model="product.is_active"
        />

        Product Active

      </label>

      <img
        v-if="product.image_url"
        :src="product.image_url"
        class="preview"
      />

      <button
        class="btn btn-primary"
      >
        Update Product
      </button>

    </form>

  </div>

</div>

</template>

<script setup>
import {
  reactive,
  ref,
  onMounted
} from 'vue'

import {
  useRoute,
  useRouter
} from 'vue-router'

import api from '@/services/api'

const route = useRoute()
const router = useRouter()

const product = reactive({})

const categories = ref([])

const loadProduct = async () => {

  const res =
    await api.get(
      `/artisan/products/${route.params.id}`
    )

  Object.assign(
    product,
    res.data.product
  )
}

const loadCategories = async () => {

  const res =
    await api.get('/categories/')

  categories.value =
    res.data
}

const save = async () => {

  await api.put(
    `/artisan/products/${route.params.id}`,
    product
  )

  router.push(
    '/artisan/products'
  )
}

onMounted(async () => {

  await loadCategories()

  await loadProduct()

})
</script>

<style scoped>
.form-card{
  max-width:900px;
  margin:auto;
  padding:2rem;
}

.form{
  display:grid;
  gap:1rem;
}

.preview{
  width:250px;
  border-radius:12px;
}
</style>