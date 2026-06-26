<template>
  <div class="profile-page">

    <div class="container">

      <div class="page-header">
        <h1>Artisan Profile</h1>
        <p>Manage your public artisan identity and showcase your craft.</p>
      </div>

      <div class="card profile-card">

        <div class="profile-top">

          <div class="profile-image-section">

            <img
              :src="profile.profile_image || defaultAvatar"
              class="profile-image"
            />

            <span
              v-if="profile.verified"
              class="badge badge-verified"
            >
              ✓ Verified Artisan
            </span>

          </div>

          <div class="profile-info">

            <h2>{{ profile.full_name }}</h2>

            <p>{{ profile.email }}</p>

            <p class="specialization">
              {{ profile.specialization }}
            </p>

          </div>

        </div>

      </div>

      <div class="divider">
        Personal Information
      </div>

      <div class="card form-card">

        <div class="grid-2">

          <div>
            <label>Full Name</label>

            <input
              v-model="profile.full_name"
              class="input"
            />
          </div>

          <div>
            <label>Phone Number</label>

            <input
              v-model="profile.phone"
              class="input"
            />
          </div>

          <div>
            <label>Location</label>

            <input
              v-model="profile.location"
              class="input"
            />
          </div>

          <div>
            <label>Specialization</label>

            <input
              v-model="profile.specialization"
              class="input"
            />
          </div>

          <div>
            <label>Years of Experience</label>

            <input
              type="number"
              v-model="profile.years_experience"
              class="input"
            />
          </div>

        </div>

        <div class="bio-section">

          <label>Bio</label>

          <textarea
            v-model="profile.bio"
            class="input bio-input"
          ></textarea>

        </div>

      </div>

      <div class="divider">
        Social Presence
      </div>

      <div class="card form-card">

        <div class="grid-2">

          <div>
            <label>Instagram URL</label>

            <input
              v-model="profile.instagram_url"
              class="input"
            />
          </div>

          <div>
            <label>Website URL</label>

            <input
              v-model="profile.website_url"
              class="input"
            />
          </div>

        </div>

      </div>

      <div class="action-section">
        <router-link
          to="/artisan/dashboard"
          class="btn btn-primary-outline"
        >
          Back to Dashboard
        </router-link>

        <button
          class="btn btn-primary"
          @click="saveProfile"
        >
          Save Changes
        </button>


      </div>

    </div>

  </div>
</template>

<script setup>
import axios from "axios"
import { ref, onMounted } from "vue"

const defaultAvatar =
  "https://via.placeholder.com/200"

const profile = ref({})

const fetchProfile = async () => {

  try {

    const token =
      localStorage.getItem("shilpsetu_token")

    const response = await axios.get(
      "http://localhost:5000/api/artisans/me",
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )

    profile.value = response.data

  } catch (error) {

    console.error(error)

  }
}

const saveProfile = async () => {

  try {

    const token =
      localStorage.getItem("shilpsetu_token")

    await axios.put(
      "http://localhost:5000/api/artisans/me",
      profile.value,
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )

    alert("Profile updated successfully")

  } catch (error) {

    console.error(error)

    alert("Failed to update profile")

  }

}

onMounted(() => {
  fetchProfile()
})
</script>

<style scoped>

.profile-page{
  min-height:100vh;
  background:var(--color-bg);
  padding:40px 0;
}

.page-header{
  text-align:center;
  margin-bottom:40px;
}

.page-header p{
  margin-top:10px;
  color:var(--color-text-muted);
}

.profile-card{
  padding:30px;
  margin-bottom:30px;
}

.profile-top{
  display:flex;
  align-items:center;
  gap:30px;
}

.profile-image{
  width:140px;
  height:140px;
  border-radius:50%;
  object-fit:cover;
  border:4px solid var(--color-primary);
}

.profile-image-section{
  display:flex;
  flex-direction:column;
  gap:12px;
  align-items:center;
}

.profile-info h2{
  margin-bottom:8px;
}

.specialization{
  color:var(--color-accent);
  font-weight:600;
}

.form-card{
  padding:30px;
}

label{
  display:block;
  margin-bottom:8px;
  font-weight:600;
  color:var(--color-text-primary);
}

.bio-section{
  margin-top:24px;
}

.bio-input{
  min-height:140px;
  resize:vertical;
}

.action-section{
  margin-top:30px;
  text-align:center;
}

@media(max-width:768px){

  .profile-top{
    flex-direction:column;
    text-align:center;
  }

}
</style>