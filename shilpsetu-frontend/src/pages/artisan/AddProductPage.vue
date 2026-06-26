<template>

<div class="container section">

  <div class="card form-card">

    <h1>Add Product</h1>

    <form
      @submit.prevent="submit"
      class="form"
    >

      <div class="form-group">

  <label>
    Category
  </label>

  <select
    v-model="form.category_id"
    class="input"
    required
  >

    <option disabled value="">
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
        v-model="form.name"
        class="input"
        placeholder="Product Name"
      />

      <textarea
        v-model="form.description"
        class="input"
        rows="5"
        placeholder="Description"
      />

      <input
        type="number"
        v-model="form.price"
        class="input"
        placeholder="Price"
      />

      <input
        type="number"
        v-model="form.stock"
        class="input"
        placeholder="Stock"
      />

      <input
        v-model="form.image_url"
        class="input"
        placeholder="Image URL"
      />

      <img
        v-if="form.image_url"
        :src="form.image_url"
        class="preview"
      />

      <button
        class="btn btn-primary"
      >
        Save Product
      </button>
      <button class="btn btn-primary" @click="router.push('/artisan/products')">Back to Products</button>

    </form>

  </div>

</div>

</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/services/api'
import { ref, onMounted } from "vue"

const categories = ref([])

const router = useRouter()

const form = reactive({
  name:'',
  description:'',
  price:'',
  stock:'',
  image_url:'',
  category_id:''
})

const submit = async () => {

  await api.post(
    '/artisan/products/',
    form
  )

  router.push(
    '/artisan/products'
  )
}

const loadCategories = async () => {

  const res =
    await api.get("/categories/")

  categories.value =
    res.data
}

onMounted(() => {
  loadCategories()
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