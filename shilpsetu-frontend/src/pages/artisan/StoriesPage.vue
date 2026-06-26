<template>
  <div class="page">

    <div class="page-header">
      <div>
        <h1>My Stories</h1>
        <p>Share the journey behind your craft</p>
      </div>

      <router-link
        to="/artisan/stories/add"
        class="btn btn-primary"
      >
        + Add Story
      </router-link>
    </div>

    <div
      v-if="loading"
      class="empty-state"
    >
      Loading...
    </div>

    <div
      v-else
      class="stories-grid"
    >

      <div
        v-for="story in stories"
        :key="story.id"
        class="story-card"
      >
        <img
          :src="story.image_url || defaultImage"
          class="story-image"
        >

        <div class="story-body">

          <h3>{{ story.title }}</h3>

          <p>
            {{
              story.story.substring(0,120)
            }}...
          </p>

          <div class="actions">

            <router-link
              :to="`/artisan/stories/${story.id}`"
              class="btn btn-primary"
            >
              View
            </router-link>

            <router-link
              :to="`/artisan/stories/edit/${story.id}`"
              class="btn btn-outline"
            >
              Edit
            </router-link>

            <button
              class="btn btn-danger"
              @click="deleteStory(story.id)"
            >
              Delete
            </button>

          </div>

        </div>
        <h3>{{ story.title }}</h3>

    <p
      v-if="story.video_url"
      class="video-badge"
    >
      🎥 Making Process Video
      </p>

    <p>
      {{ story.story.substring(0,120) }}...
    </p>

      </div>
    </div>

  </div>
</template>

<script setup>
import { ref,onMounted } from 'vue'
import api from '@/services/api'

const stories = ref([])
const loading = ref(true)

const defaultImage =
'https://via.placeholder.com/600'

const loadStories = async () => {
  try {

    const res = await api.get(
      '/artisan/stories/'
    )

    console.log("Stories API:", res.data)

    stories.value = res.data.stories

  } catch(err) {

    console.error(err)

  } finally {

    loading.value = false

  }
}

const deleteStory = async(id)=>{

  if(
    !confirm(
      'Delete this story?'
    )
  ) return

  await api.delete(
    `/artisan/stories/${id}`
  )

  loadStories()
}

onMounted(loadStories)
</script>

<style scoped>
.page{
  padding:2rem;
}

.page-header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:2rem;
}

.stories-grid{
  display:grid;
  grid-template-columns:
    repeat(auto-fill,minmax(320px,1fr));
  gap:1.5rem;
}

.story-card{
  background:white;
  border-radius:16px;
  overflow:hidden;
  box-shadow:0 10px 30px rgba(0,0,0,.08);
}

.story-image{
  width:100%;
  height:240px;
  object-fit:cover;
}

.story-body{
  padding:1rem;
}

.actions{
  display:flex;
  gap:.5rem;
  margin-top:1rem;
}
.video-badge{
  display:inline-block;
  margin:0.5rem 0;
  padding:0.35rem 0.75rem;

  background:#e8f5e9;
  color:#2e7d32;

  border-radius:20px;

  font-size:0.85rem;
  font-weight:600;
}
</style>