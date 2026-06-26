<template>
  <div class="orders-page">

    <div class="page-header">
      <h1>My Orders</h1>
      <p>Track and manage your purchases.</p>
    </div>

    <div
      v-if="orders.length"
      class="orders-grid"
    >

      <div
        v-for="order in orders"
        :key="order.id"
        class="order-card"
      >

        <div class="order-header">

          <h3>
            Order #{{ order.id }}
          </h3>

          <span
            class="status"
            :class="order.status.toLowerCase()"
          >
            {{ order.status }}
          </span>

        </div>

        <div class="order-body">

          <div class="detail">
            <span>Total</span>
            <strong>
              ₹{{ order.total_amount }}
            </strong>
          </div>

          <div class="detail">
            <span>Payment</span>
            <strong>
              {{ order.payment_status }}
            </strong>
          </div>

          <div class="detail">
            <span>Date</span>
            <strong>
              {{ formatDate(order.created_at) }}
            </strong>
          </div>

        </div>
        <router-link
  :to="`/invoice/${order.id}`"
  class="btn-primary"
>
  View Invoice
</router-link>

      </div>

    </div>

    <div
      v-else
      class="empty-state"
    >
      No orders yet.
    </div>

  </div>
</template>

<script>
import axios from "axios";

export default {

  name: "OrdersPage",

  data() {
    return {
      orders: []
    };
  },

  async mounted() {

    try {

      const token =
        localStorage.getItem(
          "shilpsetu_token"
        );

      const response =
        await axios.get(
          "http://127.0.0.1:5000/api/orders",
          {
            headers: {
              Authorization:
                `Bearer ${token}`
            }
          }
        );

      this.orders =
        response.data;

    } catch (error) {
      console.error(error);
    }
  },

  methods: {

    formatDate(date) {

      return new Date(
        date
      ).toLocaleDateString();

    }

  }
};
</script>

<style scoped>
.orders-page {
  min-height: 100vh;
  background: #F5F3F0;
  padding: 40px;
}

.page-header {
  text-align: center;
  margin-bottom: 40px;
}

.page-header h1 {
  color: #6B4423;
}

.orders-grid {
  display: grid;
  gap: 20px;
}

.order-card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  border-left: 6px solid #8B5A3C;
  box-shadow: 0 2px 10px rgba(0,0,0,0.08);
}

.order-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
}

.order-body {
  display: flex;
  flex-wrap: wrap;
  gap: 30px;
}

.detail {
  display: flex;
  flex-direction: column;
}

.status {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 13px;
}

.status.placed {
  background: #FFF2D8;
}

.status.delivered {
  background: #DFF6DD;
}

.status.cancelled {
  background: #FFDADA;
}

.empty-state {
  background: white;
  text-align: center;
  padding: 60px;
  border-radius: 12px;
}
</style>