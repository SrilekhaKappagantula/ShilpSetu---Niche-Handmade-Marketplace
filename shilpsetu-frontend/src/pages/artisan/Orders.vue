<template>
  <div class="page">

    <div class="page-header">
      <div>
        <h1>📦 Orders</h1>
        <p>
          Manage customer orders and track fulfilment
        </p>
      </div>
    </div>

    <div
      v-if="loading"
      class="empty-state"
    >
      Loading orders...
    </div>

    <div
      v-else-if="orders.length === 0"
      class="empty-state"
    >
      <h3>No Orders Yet</h3>
      <p>
        Orders from customers will appear here.
      </p>
    </div>

    <div
      v-else
      class="orders-grid"
    >

      <div
        v-for="order in orders"
        :key="order.id"
        class="card order-card"
      >

        <div class="order-top">

          <div>
            <h3>
              Order #{{ order.id }}
            </h3>

            <p class="date">
              {{ order.created_at }}
            </p>
          </div>

          <span
            class="badge badge-primary"
          >
            {{ order.status }}
          </span>

        </div>

        <div class="order-info">

          <div>
            <strong>
              ₹{{ order.total_amount }}
            </strong>
            <span>Total</span>
          </div>

          <div>
            <strong>
              {{ order.items_count }}
            </strong>
            <span>Items</span>
          </div>

          <div>
            <strong>
              {{ order.payment_status }}
            </strong>
            <span>Payment</span>
          </div>

        </div>

        <router-link
          :to="`/artisan/orders/${order.id}`"
          class="btn btn-primary"
        >
          View Details
        </router-link>

      </div>

    </div>

  </div>
</template>

<script setup>
import { ref,onMounted } from "vue"
import api from "@/services/api"

const orders = ref([])
const loading = ref(true)

const loadOrders = async () => {
  try {

    const res =
      await api.get("/artisan/orders")

    orders.value = res.data

  } catch(err) {

    console.error(err)

  } finally {

    loading.value = false

  }
}

onMounted(loadOrders)
</script>

<style scoped>

.orders-grid{
  display:grid;
  grid-template-columns:
    repeat(auto-fill,minmax(320px,1fr));
  gap:1.5rem;
}

.order-card{
  display:flex;
  flex-direction:column;
  gap:1rem;
}

.order-top{
  display:flex;
  justify-content:space-between;
  align-items:flex-start;
}

.order-top h3{
  margin:0;
}

.date{
  color:#777;
  font-size:.9rem;
}

.order-info{
  display:grid;
  grid-template-columns:repeat(3,1fr);
  text-align:center;
  gap:1rem;
}

.order-info strong{
  display:block;
  font-size:1.1rem;
}

.order-info span{
  color:#777;
  font-size:.9rem;
}

.empty-state{
  text-align:center;
  padding:4rem;
}

</style>