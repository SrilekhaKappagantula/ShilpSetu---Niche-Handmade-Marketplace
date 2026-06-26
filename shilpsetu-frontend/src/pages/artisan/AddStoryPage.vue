<template>

<div class="form-page">

  <div class="form-card">

    <h1>Add Story</h1>

    <form @submit.prevent="submit">

      <input
        v-model="form.title"
        placeholder="Story Title"
        required
      >

      <input
        v-model="form.image_url"
        placeholder="Image URL"
      >

      <input
        v-model="form.video_url"
        placeholder="YouTube Video URL"
      />

      <textarea
        v-model="form.story"
        rows="10"
        placeholder="Tell your story..."
        required
      />

      <button
        class="btn btn-primary"
      >
        Publish Story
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
  title:'',
  story:'',
  image_url:'',
  video_url:''
})

const submit = async()=>{

  await api.post(
    '/artisan/stories/',
    form
  )

  router.push(
    '/artisan/stories'
  )
}
</script>

<style scoped>
.form-page{
  padding:2rem;
  display:flex;
  justify-content:center;
}

.form-card{
  width:800px;
  background:white;
  padding:2rem;
  border-radius:16px;
}

input,
textarea{
  width:100%;
  padding:1rem;
  margin-bottom:1rem;
}
</style>