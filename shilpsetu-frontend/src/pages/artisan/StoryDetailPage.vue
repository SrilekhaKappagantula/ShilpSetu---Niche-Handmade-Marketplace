<template>

<div class="detail-page">

  <div class="story-card">

    <img
      :src="
        story.image_url ||
        defaultImage
      "
      class="hero-image"
    >

    <div class="content">

      <h1>
        {{ story.title }}
      </h1>

      <p class="date">
        {{ formatDate(story.created_at) }}
      </p>

      <div
        v-if="embedUrl"
        class="video-wrapper"
      >

        <iframe
          :src="embedUrl"
          frameborder="0"
          allowfullscreen
        />

      </div>

      <div class="story-text">
        {{ story.story }}
      </div>

      <div class="actions">

        <router-link
          :to="
          `/artisan/stories/edit/${story.id}`
          "
          class="btn btn-primary"
        >
          Edit
        </router-link>

        <router-link
          to="/artisan/stories"
          class="btn btn-outline"
        >
          Back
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
} from 'vue'

import {
  useRoute
} from 'vue-router'

import api from '@/services/api'
import { computed } from 'vue'

const route = useRoute()

const story = ref({})

const defaultImage =
'https://via.placeholder.com/900'

const loadStory =
async()=>{

  const res =
    await api.get(
      `/artisan/stories/${route.params.id}`
    )

  story.value =
    res.data.story
}

const formatDate =
(date)=>{

  if(!date) return ''

  return new Date(
    date
  ).toLocaleDateString()
}
const embedUrl = computed(() => {

  if (!story.value.video_url)
    return ''

  const match =
    story.value.video_url.match(
      /(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&]+)/ 
    )

  if (!match)
    return ''

  return `https://www.youtube.com/embed/${match[1]}`
})

onMounted(loadStory)
</script>

<style scoped>
.detail-page{
  padding:2rem;
  display:flex;
  justify-content:center;
}

.story-card{
  width:1000px;
  background:white;
  border-radius:16px;
  overflow:hidden;
}

.hero-image{
  width:100%;
  height:500px;
  object-fit:cover;
}

.content{
  padding:2rem;
}

.date{
  color:gray;
  margin-bottom:2rem;
}

.story-text{
  white-space:pre-wrap;
  line-height:1.8;
}

.actions{
  margin-top:2rem;
  display:flex;
  gap:1rem;
}
.video-wrapper{
  margin:2rem 0;
}

.video-wrapper iframe{
  width:100%;
  height:500px;
  border-radius:16px;
}
</style>