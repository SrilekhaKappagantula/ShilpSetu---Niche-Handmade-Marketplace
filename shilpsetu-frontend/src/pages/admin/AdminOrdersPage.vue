<template>

<div class="page">

  <div class="page-header">

    <div>

      <h1>
        🛒 Manage Orders
      </h1>

      <p>
        Monitor all marketplace orders
      </p>

    </div>

  </div>

  <!-- STATS -->

  <div class="stats-grid">

    <div class="stat-card">
      <h2>
        {{ stats.total_orders }}
      </h2>
      <p>Total Orders</p>
    </div>

    <div class="stat-card">
      <h2>
        {{ stats.placed }}
      </h2>
      <p>Placed</p>
    </div>

    <div class="stat-card">
      <h2>
        {{ stats.delivered }}
      </h2>
      <p>Delivered</p>
    </div>

    <div class="stat-card">
      <h2>
        ₹{{ stats.revenue }}
      </h2>
      <p>Revenue</p>
    </div>

  </div>

  <!-- SEARCH -->

  <div class="card search-card">

    <input
      v-model="search"
      class="input"
      placeholder="Search order id..."
    >

  </div>

  <!-- TABLE -->

  <div class="card">

    <div class="table-wrapper">

      <table class="table">

        <thead>

          <tr>

            <th>ID</th>
            <th>Customer</th>
            <th>Status</th>
            <th>Payment</th>
            <th>Total</th>
            <th>Date</th>

          </tr>

        </thead>

        <tbody>

          <tr
            v-for="order in filteredOrders"
            :key="order.id"
          >

            <td>
              #{{ order.id }}
            </td>

            <td>
              {{ order.customer }}
            </td>

            <td>

              <span
                :class="
                  getStatusClass(
                    order.status
                  )
                "
              >
                {{ order.status }}
              </span>

            </td>

            <td>

              <span
                :class="
                  order.payment_status ===
                  'Paid'
                  ? 'badge badge-success'
                  : 'badge badge-warning'
                "
              >
                {{
                  order.payment_status
                }}
              </span>

            </td>

            <td>
              ₹{{ order.total }}
            </td>

            <td>
              {{
                formatDate(
                  order.created_at
                )
              }}
            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </div>

</div>

</template>

<script setup>

import {
  ref,
  computed,
  onMounted
} from 'vue'

import api from '@/services/api'

const orders = ref([])

const stats = ref({})

const search = ref('')

const loadOrders =
async () => {

  const res =
    await api.get(
      '/admin/orders/'
    )

  orders.value =
    res.data
}

const loadStats =
async () => {

  const res =
    await api.get(
      '/admin/orders/stats'
    )

  stats.value =
    res.data
}

const filteredOrders =
computed(() => {

  return orders.value.filter(
    o =>
      String(o.id)
      .includes(search.value)
  )

})

const getStatusClass =
(status) => {

  if(status === 'Delivered')
    return 'badge badge-success'

  if(status === 'Shipped')
    return 'badge badge-primary'

  if(status === 'Processing')
    return 'badge badge-warning'

  return 'badge badge-secondary'
}

const formatDate =
(date) => {

  return new Date(
    date
  ).toLocaleDateString()
}

onMounted(() => {

  loadOrders()
  loadStats()

})

</script>

<style scoped>

.stats-grid{
  display:grid;
  grid-template-columns:
  repeat(auto-fit,minmax(220px,1fr));
  gap:1rem;
  margin-bottom:2rem;
}

.stat-card{
  background:white;
  padding:1.5rem;
  border-radius:16px;
  text-align:center;
  box-shadow:
  0 4px 15px rgba(0,0,0,.08);
}

.search-card{
  margin-bottom:2rem;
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