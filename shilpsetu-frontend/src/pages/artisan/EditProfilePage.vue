<template>
  <div class="edit-profile-page">

    <div class="container-dashboard">

      <div class="card-dashboard">

        <h2>Edit Profile</h2>

        <form @submit.prevent="updateProfile">

          <div class="form-grid">

            <div class="form-group">
              <label>Full Name</label>
              <input
                v-model="form.full_name"
                type="text"
              />
            </div>

            <div class="form-group">
              <label>Email</label>
              <input
                v-model="form.email"
                disabled
              />
            </div>

            <div class="form-group">
              <label>Phone</label>
              <input
                v-model="form.phone"
              />
            </div>

            <div class="form-group">
              <label>Location</label>
              <input
                v-model="form.location"
              />
            </div>

            <div class="form-group">
              <label>Specialization</label>
              <input
                v-model="form.specialization"
              />
            </div>

            <div class="form-group">
              <label>Years Experience</label>
              <input
                type="number"
                v-model="form.years_experience"
              />
            </div>

            <div class="form-group full-width">
              <label>Profile Image URL</label>
              <input
                v-model="form.profile_image"
              />
            </div>

            <div class="form-group full-width">
              <label>Instagram URL</label>
              <input
                v-model="form.instagram_url"
              />
            </div>

            <div class="form-group full-width">
              <label>Website URL</label>
              <input
                v-model="form.website_url"
              />
            </div>

            <div class="form-group full-width">
              <label>Bio</label>
              <textarea
                rows="5"
                v-model="form.bio"
              ></textarea>
            </div>

          </div>

          <button
            type="submit"
            class="btn-save"
          >
            Save Changes
          </button>

        </form>

      </div>

    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from "vue"
import axios from "axios"

const form = ref({
  full_name: "",
  email: "",
  phone: "",
  profile_image: "",
  bio: "",
  location: "",
  specialization: "",
  years_experience: 0,
  instagram_url: "",
  website_url: ""
})


const loadProfile = async () => {
  const token =
    localStorage.getItem(
      "shilpsetu_token"
    )

  try {

    const response = await axios.get(
      "http://localhost:5000/api/artisans/me",
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )

    form.value = response.data

  }
  catch (error) {

      console.error("Update Error:", error)

      if (error.response) {
        console.log("Status:", error.response.status)
        console.log("Data:", error.response.data)
      }

    }
}

const updateProfile = async () => {

  try {

    const token =
      localStorage.getItem(
        "shilpsetu_token"
      )

    await axios.put(
      "http://localhost:5000/api/artisans/me",
      form.value,
      {
        headers: {
          Authorization: `Bearer ${token}`
        }
      }
    )

    alert("Profile updated successfully")

  } catch (error) {

      console.error("Update Error:", error)

      if (error.response) {
        console.log("Status:", error.response.status)
        console.log("Data:", error.response.data)
      }

    }
}

onMounted(() => {
  loadProfile()
})
</script>

<style scoped>

.edit-profile-page {
  min-height: 100vh;
  background: #F9F4EE;
  padding: 3rem 0;
}

.container-dashboard {
  max-width: 1100px;
  margin: auto;
  padding: 0 2rem;
}

.card-dashboard {
  background: white;
  padding: 2rem;
  border-radius: 16px;
  box-shadow: 0 4px 15px rgba(0,0,0,.08);
}

h2 {
  margin-bottom: 2rem;
  color: #1B6B5A;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2,1fr);
  gap: 1.5rem;
}

.full-width {
  grid-column: span 2;
}

.form-group {
  display: flex;
  flex-direction: column;
}

label {
  margin-bottom: .5rem;
  font-weight: 600;
}

input,
textarea {
  padding: .8rem;
  border: 1px solid #D4C4B0;
  border-radius: 8px;
}

.btn-save {
  margin-top: 2rem;
  background: #1B6B5A;
  color: white;
  border: none;
  padding: 1rem 2rem;
  border-radius: 8px;
  cursor: pointer;
}

.btn-save:hover {
  background: #145346;
}

@media(max-width:768px){

  .form-grid{
    grid-template-columns:1fr;
  }

  .full-width{
    grid-column:span 1;
  }
}

</style>