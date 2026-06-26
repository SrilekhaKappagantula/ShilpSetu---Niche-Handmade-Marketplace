<template>
  <div class="stories-page">

    <div class="page-header">
      <h1>Meet The Makers</h1>
      <p>
        Discover the stories behind every handcrafted creation
      </p>
    </div>

    <div
      v-if="loading"
      class="loading"
    >
      Loading stories...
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
          :src="
            story.image_url ||
            placeholder
          "
          class="story-image"
        />

        <div class="story-content">

          <div class="artisan">

            <img
              :src="
                story.artisan.profile_image ||
                placeholder
              "
              class="avatar"
            />

            <div>

              <h4>
                {{ story.artisan.full_name }}
              </h4>

              <p>
                {{
                  story.artisan.specialization
                }}
              </p>

              <span
                v-if="
                  story.artisan.verified
                "
                class="verified"
              >
                ✓ Verified Artisan
              </span>

            </div>

          </div>

          <h3>
            {{ story.title }}
          </h3>

          <p class="story-text">
            {{
              story.story.slice(
                0,
                250
              )
            }}...
          </p>
          <div class="actions">

            <a
              v-if="story.video_url"
              :href="story.video_url"
              target="_blank"
              class="btn-primary"
            >
              ▶ View Video
            </a>

          </div>

          <div class="footer">

            <span>
              {{ story.created_at }}
            </span>

          </div>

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

const stories = ref([])
const loading = ref(true)

const placeholder =
  "https://via.placeholder.com/500"

const loadStories =
async () => {

  try {

    const res =
      await api.get(
        "/stories/"
      )

    stories.value =
      res.data || []

  }

  catch (err) {

    console.error(err)

  }

  finally {

    loading.value = false

  }

}

onMounted(() => {

  loadStories()

})

</script>

<style scoped>

.stories-page{
  padding:2rem;
  background:#f8f6f3;
  min-height:100vh;
}

.page-header{
  text-align:center;
  margin-bottom:2rem;
}

.page-header h1{
  color:#6b4423;
}

.page-header p{
  color:#666;
}

.stories-grid{
  display:grid;
  grid-template-columns:
  repeat(auto-fill,minmax(350px,1fr));
  gap:1.5rem;
}

.story-card{
  background:white;
  border-radius:18px;
  overflow:hidden;
  box-shadow:
  0 6px 16px rgba(0,0,0,.08);
  transition:.3s;
}

.story-card:hover{
  transform:translateY(-5px);
}

.story-image{
  width:100%;
  height:250px;
  object-fit:cover;
}

.story-content{
  padding:1rem;
}

.artisan{
  display:flex;
  gap:1rem;
  align-items:center;
  margin-bottom:1rem;
}

.avatar{
  width:55px;
  height:55px;
  border-radius:50%;
  object-fit:cover;
}

.verified{
  color:green;
  font-size:.8rem;
}

.story-content h3{
  margin-bottom:.75rem;
  color:#6b4423;
}

.story-text{
  color:#666;
  line-height:1.6;
}

.footer{
  margin-top:1rem;
  color:#999;
  font-size:.9rem;
}

.loading{
  text-align:center;
  padding:3rem;
}

</style>