<template>

  <div class="container section">

    <h1>Edit Profile</h1>

    <div class="card form-card">

      <div class="grid-2">

        <div>
          <label>Full Name</label>

          <input
            class="input"
            v-model="form.full_name"
          />
        </div>

        <div>
          <label>Phone</label>

          <input
            class="input"
            v-model="form.phone"
          />
        </div>

      </div>

      <div class="actions">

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
import { useRouter } from "vue-router"

const router = useRouter()

const form = ref({})

const loadProfile = async () => {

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

  form.value = response.data

}

const saveProfile = async () => {

  try {

    const token =
      localStorage.getItem(
        "shilpsetu_token"
      )

    await axios.put(
      "http://localhost:5000/api/users/me",
      form.value,
      {
        headers: {
          Authorization:
            `Bearer ${token}`
        }
      }
    )

    router.push("/buyer/profile")

  } catch (err) {

    console.error(err)

  }

}

onMounted(loadProfile)
</script>

<style scoped>
.form-card{
  padding:30px;
}

.actions{
  margin-top:30px;
}
</style>