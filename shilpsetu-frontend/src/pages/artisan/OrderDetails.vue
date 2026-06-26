<template>

<div
  class="page"
  v-if="order"
>

  <div class="page-header">

    <div>

      <h1>
        📦 Order #{{ order.id }}
      </h1>

      <p>
        View and manage order details
      </p>

    </div>

    <router-link
      to="/artisan/orders"
      class="btn btn-outline"
    >
      ← Back
    </router-link>

  </div>

  <!-- ORDER SUMMARY -->

  <div class="summary-grid">

    <div class="card">

      <h3>Status</h3>

      <span
        class="badge badge-primary"
      >
        {{ order.status }}
      </span>

    </div>

    <div class="card">

      <h3>Payment</h3>

      <p>
        {{ order.payment_status }}
      </p>

    </div>

    <div class="card">

      <h3>Total Amount</h3>

      <p>
        ₹{{ order.total_amount }}
      </p>

    </div>

  </div>

  <!-- ITEMS -->

  <div class="card">

    <h2>
      Ordered Products
    </h2>

    <table class="table">

      <thead>

        <tr>
          <th>Product</th>
          <th>Price</th>
          <th>Qty</th>
          <th>Subtotal</th>
        </tr>

      </thead>

      <tbody>

        <tr
          v-for="item in order.items"
          :key="item.product_name"
        >
          <td>
            {{ item.product_name }}
          </td>

          <td>
            ₹{{ item.price }}
          </td>

          <td>
            {{ item.quantity }}
          </td>

          <td>
            ₹{{ item.subtotal }}
          </td>
        </tr>

      </tbody>

    </table>

  </div>

  <!-- STATUS UPDATE -->

  <div class="card">

    <h2>
      Update Status
    </h2>

    <div class="status-row">

      <select
        v-model="selectedStatus"
        class="input"
      >
        <option>
          Placed
        </option>

        <option>
          Accepted
        </option>

        <option>
          Processing
        </option>

        <option>
          Shipped
        </option>

        <option>
          Delivered
        </option>

      </select>

      <button
        class="btn btn-primary"
        @click="updateStatus"
      >
        Save Changes
      </button>

    </div>

  </div>

</div>

</template>

<script setup>

import { ref,onMounted } from "vue"
import { useRoute } from "vue-router"
import api from "@/services/api"

const route = useRoute()

const order = ref(null)

const selectedStatus = ref("")

const loadOrder = async () => {

  const res =
    await api.get(
      `/artisan/orders/${route.params.id}`
    )

  order.value = res.data

  selectedStatus.value =
    res.data.status
}

const updateStatus = async () => {

  await api.put(
    `/artisan/orders/${route.params.id}/status`,
    {
      status:
      selectedStatus.value
    }
  )

  order.value.status =
    selectedStatus.value

  alert(
    "Order status updated"
  )
}

onMounted(loadOrder)

</script>

<style scoped>

.summary-grid{
  display:grid;
  grid-template-columns:
    repeat(auto-fit,minmax(220px,1fr));
  gap:1.5rem;
  margin-bottom:2rem;
}

.summary-grid h3{
  margin-bottom:.5rem;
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
  text-align:left;
}

.status-row{
  display:flex;
  gap:1rem;
  align-items:center;
}

.input{
  padding:.8rem;
  border:1px solid #ddd;
  border-radius:10px;
  min-width:250px;
}

</style>