<template>

<div class="page">

  <div class="page-header">

    <div>

      <h1>
        ➕ Add Category
      </h1>

      <p>
        Create a new product category
      </p>

    </div>

  </div>

  <div class="card form-card">

    <form
      @submit.prevent="saveCategory"
      class="form"
    >

      <div>

        <label>
          Category Name
        </label>

        <input
          v-model="form.name"
          class="input"
          placeholder="e.g. Pottery"
        >

      </div>

      <div>

        <label>
          Category Image URL
        </label>

        <input
          v-model="form.image_url"
          class="input"
          placeholder="https://..."
        >

      </div>

      <img
        v-if="form.image_url"
        :src="form.image_url"
        class="preview"
      >

      <button
        class="btn btn-primary"
      >
        Add Category
      </button>

    </form>

  </div>

</div>

</template>

<script setup>

import { reactive } from 'vue'
import { useRouter } from 'vue-router'

import api from '@/services/api'

const router = useRouter()

const form = reactive({

  name: '',
  image_url: ''

})

const saveCategory = async () => {

  console.log(form)

  try {

    const res = await api.post(
      '/admin/categories/',
      form
    )

    console.log(res.data)

    alert('Category Added')

    router.push('/admin/categories')

  } catch(err) {

    console.log(err)

    alert('Failed')
  }
}

</script>

<style scoped>

.form-card{
  max-width:700px;
  margin:auto;
  padding:2rem;
}

.form{
  display:grid;
  gap:1rem;
}

.preview{
  width:100%;
  max-height:250px;
  object-fit:cover;
  border-radius:12px;
}

label{
  display:block;
  margin-bottom:.5rem;
  font-weight:600;
}

</style>