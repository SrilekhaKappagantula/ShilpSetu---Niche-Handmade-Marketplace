<template>
  <div class="profile-page">

    <div class="container">

      <div class="page-header">
        <h1>Buyer Profile</h1>
        <p>
          Manage your account information and shopping activity.
        </p>
      </div>

      <!-- Profile Card -->
      <div class="card profile-card">

        <div class="profile-top">

          <div class="profile-image-section">

            <img
              :src="profile.profile_image || defaultImage"
              class="profile-image"
            />

            <span class="badge badge-primary">
              Buyer Account
            </span>

          </div>

          <div class="profile-info">

            <h2>{{ profile.full_name }}</h2>

            <p>{{ profile.email }}</p>

            <p class="member-text">
              Welcome back to ShilpSetu
            </p>

          </div>

        </div>

      </div>

      <!-- Personal Information -->
      <div class="divider">
        Personal Information
      </div>

      <div class="card form-card">

        <div class="grid-2">

          <div>
            <label>Full Name</label>

            <input
              :value="profile.full_name"
              class="input"
              disabled
            />
          </div>

          <div>
            <label>Email Address</label>

            <input
              :value="profile.email"
              class="input"
              disabled
            />
          </div>

          <div>
            <label>Phone Number</label>

            <input
              :value="profile.phone"
              class="input"
              disabled
            />
          </div>

          <div>
            <label>Account Type</label>

            <input
              value="Buyer"
              class="input"
              disabled
            />
          </div>

        </div>

      </div>

      <!-- Shopping Activity -->
      <div class="divider">
        Shopping Activity
      </div>

      <div class="grid-3 stats-grid">

        <div class="card stat-card">
          <h2>{{ profile.stats?.orders || 0 }}</h2>
          <p>Total Orders</p>
        </div>

        <div class="card stat-card">
          <h2>{{ profile.stats?.wishlist || 0 }}</h2>
          <p>Wishlist Items</p>
        </div>

        <div class="card stat-card">
          <h2>{{ profile.stats?.addresses || 0 }}</h2>
          <p>Saved Addresses</p>
        </div>

      </div>

      <!-- Actions -->
      <div class="action-section">

        <router-link
          to="/"
          class="btn btn-primary-outline"
        >
          Back Home
        </router-link>

        <router-link
          to="/addresses"
          class="btn btn-primary-outline"
        >
          Manage Addresses
        </router-link>

        <router-link
          to="/profile/edit"
          class="btn btn-primary"
        >
          Edit Profile
        </router-link>

      </div>

    </div>

  </div>
</template>

<script setup>
import axios from "axios"
import { ref, onMounted } from "vue"

const profile = ref({})

const defaultImage =
  "https://via.placeholder.com/200"

const fetchProfile = async () => {

  try {

    const token =
      localStorage.getItem(
        "shilpsetu_token"
      )

    const response =
      await axios.get(
        "http://localhost:5000/api/users/me",
        {
          headers: {
            Authorization:
              `Bearer ${token}`
          }
        }
      )

    profile.value = response.data

  } catch (err) {

    console.error(err)

  }

}

onMounted(fetchProfile)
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

.member-text{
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

.stats-grid{
  margin-top:20px;
}

.stat-card{
  text-align:center;
  padding:30px;
}

.stat-card h2{
  margin-bottom:8px;
  color:var(--color-primary);
}

.action-section{
  margin-top:30px;
  display:flex;
  justify-content:center;
  gap:16px;
  flex-wrap:wrap;
}

@media(max-width:768px){

  .profile-top{
    flex-direction:column;
    text-align:center;
  }

}

</style>