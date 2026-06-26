<template>

<div class="form-page">

  <div class="form-card">

    <h1>Edit Story</h1>

    <form @submit.prevent="updateStory">

      <input
        v-model="form.title"
      >

      <input
        v-model="form.image_url"
      >
      <input
        v-model="form.video_url"
        placeholder="YouTube Video URL"
      />
      <textarea
        rows="10"
        v-model="form.story"
      />

      <button
        class="btn btn-primary"
      >
        Save Changes
      </button>

    </form>

  </div>

</div>

</template>

<script setup>
import {
  reactive,
  onMounted
} from 'vue'

import {
  useRoute,
  useRouter
} from 'vue-router'

import api from '@/services/api'

const route = useRoute()
const router = useRouter()

const form = reactive({
  title:'',
  story:'',
  image_url:''
})

const loadStory =
async()=>{

  const res =
    await api.get(
      `/artisan/stories/${route.params.id}`
    )

  Object.assign(
    form,
    res.data.story
  )
}

const updateStory =
async()=>{

  await api.put(
    `/artisan/stories/${route.params.id}`,
    form
  )

  router.push(
    '/artisan/stories'
  )
}

onMounted(loadStory)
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