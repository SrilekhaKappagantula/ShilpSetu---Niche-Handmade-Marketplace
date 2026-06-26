<template>

<div class="page">

  <div class="page-header">

    <div>

      <h1>👥 Manage Users</h1>

      <p>
        Manage buyers, artisans and administrators
      </p>

    </div>

  </div>

  <div class="stats-grid">

    <div class="stat-card">
      <h3>{{ users.length }}</h3>
      <p>Total Users</p>
    </div>

    <div class="stat-card">
      <h3>{{ activeUsers }}</h3>
      <p>Active Users</p>
    </div>

    <div class="stat-card">
      <h3>{{ artisans }}</h3>
      <p>Artisans</p>
    </div>

    <div class="stat-card">
      <h3>{{ buyers }}</h3>
      <p>Buyers</p>
    </div>

  </div>

  <div class="card">

    <div class="table-wrapper">

      <table class="table">

        <thead>

          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Role</th>
            <th>Status</th>
            <th>Action</th>
          </tr>

        </thead>

        <tbody>

          <tr
            v-for="user in users"
            :key="user.id"
          >

            <td>

              <strong>
                {{ user.name }}
              </strong>

            </td>

            <td>
              {{ user.email }}
            </td>

            <td>
              {{ user.phone }}
            </td>

            <td>

              <span
                :class="roleClass(user.role)"
              >
                {{ user.role }}
              </span>

            </td>

            <td>

              <span
                :class="
                  user.active
                    ? 'badge badge-success'
                    : 'badge badge-danger'
                "
              >
                {{
                  user.active
                  ? 'Active'
                  : 'Inactive'
                }}
              </span>

            </td>

            <td>

              <button
                class="btn btn-outline"
                @click="toggleUser(user.id)"
              >
                {{
                  user.active
                  ? 'Deactivate'
                  : 'Activate'
                }}
              </button>

            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </div>
  <router-link
      to="/admin/dashboard"
      class="btn btn-primary">Back to Dashboard</router-link>

</div>

</template>

<script setup>

import {
  ref,
  computed,
  onMounted
} from 'vue'

import api from '@/services/api'

const users = ref([])

const loadUsers = async () => {

  const res =
    await api.get(
      '/admin/users/'
    )

  users.value =
    res.data
}

const toggleUser =
async (id) => {

  await api.put(
    `/admin/users/${id}/toggle`
  )

  await loadUsers()
}

const activeUsers =
computed(() =>
  users.value.filter(
    u => u.active
  ).length
)

const artisans =
computed(() =>
  users.value.filter(
    u => u.role === 'artisan'
  ).length
)

const buyers =
computed(() =>
  users.value.filter(
    u => u.role === 'buyer'
  ).length
)

const roleClass =
(role) => {

  if(role === 'admin')
    return 'badge badge-danger'

  if(role === 'artisan')
    return 'badge badge-primary'

  return 'badge badge-success'
}

onMounted(loadUsers)

</script>

<style scoped>

.stats-grid{
  display:grid;
  grid-template-columns:
  repeat(auto-fit,minmax(200px,1fr));
  gap:1rem;
  margin-bottom:2rem;
}

.stat-card{
  background:white;
  padding:1.5rem;
  border-radius:16px;
  text-align:center;
  box-shadow:
  0 4px 20px rgba(0,0,0,.08);
}

.stat-card h3{
  font-size:2rem;
  margin:0;
}

.stat-card p{
  color:#777;
}

.table-wrapper{
  overflow-x:auto;
}

.table{
  width:100%;
  border-collapse:collapse;
}

.table th,
.table td{
  padding:1rem;
  border-bottom:
  1px solid #eee;
}

.table th{
  text-align:left;
}

</style>