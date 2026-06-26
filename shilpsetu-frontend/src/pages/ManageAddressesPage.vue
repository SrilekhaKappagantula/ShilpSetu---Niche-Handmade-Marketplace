<template>
  <div class="profile-page">

    <div class="container">

      <div class="page-header">
        <h1>Manage Addresses</h1>
        <p>
          Add and manage your shipping addresses.
        </p>
      </div>

      <!-- Stats -->
      <div class="grid-3 stats-grid">

        <div class="card stat-card">
          <h2>{{ addresses.length }}</h2>
          <p>Saved Addresses</p>
        </div>

      </div>

      <!-- Add Address -->

      <div class="divider">
        Add New Address
      </div>

      <div class="card form-card">

        <div class="grid-2">

          <div class="full-width">
            <label>Address</label>

            <textarea
              v-model="form.full_address"
              class="input"
            />
          </div>

          <div>
            <label>City</label>

            <input
              v-model="form.city"
              class="input"
            />
          </div>

          <div>
            <label>State</label>

            <input
              v-model="form.state"
              class="input"
            />
          </div>

          <div>
            <label>Pincode</label>

            <input
              v-model="form.pincode"
              class="input"
            />
          </div>

          <div>
            <label>Country</label>

            <input
              v-model="form.country"
              class="input"
            />
          </div>

        </div>

        <router-link to="/buyer/profile" class="btn btn-secondary-outline">
          Back to Profile
        </router-link>

        <button
          class="btn btn-primary"
          @click="saveAddress"
        >
          Add Address
        </button>

      </div>

      <!-- Existing Addresses -->

      <div class="divider">
        Saved Addresses
      </div>

      <div
        v-for="address in addresses"
        :key="address.id"
        class="card address-card"
      >

        <h3>{{ address.city }}</h3>

        <p>{{ address.full_address }}</p>

        <p>
          {{ address.state }}
          -
          {{ address.pincode }}
        </p>

        <p>{{ address.country }}</p>

        <div class="address-actions">

          <button
            class="btn btn-primary-outline"
            @click="editAddress(address)"
          >
            Edit
          </button>

          <button
            class="btn btn-danger"
            @click="deleteAddress(address.id)"
          >
            Delete
          </button>

        </div>

      </div>

    </div>

  </div>
</template>

<script setup>
import axios from "axios"
import { ref, onMounted } from "vue"

const addresses = ref([])

const form = ref({
  full_address: "",
  city: "",
  state: "",
  pincode: "",
  country: "India"
})

const token =
  localStorage.getItem(
    "shilpsetu_token"
  )

const authConfig = {
  headers: {
    Authorization:
      `Bearer ${token}`
  }
}

const loadAddresses = async () => {

  const response = await axios.get(
    "http://localhost:5000/api/users/addresses",
    authConfig
  )

  addresses.value = response.data
}

const saveAddress = async () => {

  await axios.post(
    "http://localhost:5000/api/users/addresses",
    form.value,
    authConfig
  )

  form.value = {
    full_address: "",
    city: "",
    state: "",
    pincode: "",
    country: "India"
  }

  loadAddresses()
}

const deleteAddress = async (id) => {

  if (
    !confirm(
      "Delete this address?"
    )
  ) return

  await axios.delete(
    `http://localhost:5000/api/users/addresses/${id}`,
    authConfig
  )

  loadAddresses()
}

const editAddress = (address) => {

  form.value = { ...address }

}
onMounted(loadAddresses)
</script>

.profile-page{
  min-height:100vh;
  background:var(--color-bg);
  padding:40px 0;
}

<style scoped>
.page-header{
  text-align:center;
  margin-bottom:40px;
}

.form-card{
  padding:30px;
}

.address-card{
  padding:24px;
  margin-bottom:20px;
}

.address-actions{
  display:flex;
  gap:12px;
  margin-top:16px;
}

.stats-grid{
  margin-bottom:30px;
}
</style>