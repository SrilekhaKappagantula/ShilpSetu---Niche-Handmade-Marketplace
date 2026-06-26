<template>
  <div class="checkout-page">

    <div class="page-header">
      <h1>Checkout</h1>
      <p>Review your order before placing it.</p>
    </div>

    <div class="checkout-layout">

      <!-- Order Items -->
      <div class="card">

        <h2>Order Summary</h2>

        <div
          v-for="item in items"
          :key="item.product_id"
          class="cart-item"
        >
          <div>
            <h3>{{ item.name }}</h3>

            <p>
              ₹{{ item.price }} × {{ item.quantity }}
            </p>
          </div>

          <div class="subtotal">
            ₹{{ item.subtotal }}
          </div>
        </div>

      </div>

      <!-- Address & Total -->
      <div class="card sidebar">

        <h2>Delivery Address</h2>

        <select v-model="selectedAddress">
          <option disabled value="">
            Select Address
          </option>

          <option
            v-for="address in addresses"
            :key="address.id"
            :value="address.id"
          >
            {{ address.full_address }}
          </option>
        </select>

        <div class="total-section">

          <div class="row">
            <span>Total Amount</span>
            <strong>₹{{ total }}</strong>
          </div>

        </div>

        <button
          class="btn-place-order"
          @click="placeOrder"
        >
          Place Order
        </button>

      </div>

    </div>

  </div>
</template>

<script>
import axios from "axios";

export default {
  name: "CheckoutPage",

  data() {
    return {
      items: [],
      addresses: [],
      total: 0,
      selectedAddress: ""
    };
  },

  async mounted() {

  const token =
    localStorage.getItem(
      "shilpsetu_token"
    )

  console.log("TOKEN =", token)

  try {

    const response =
      await axios.get(
        "http://127.0.0.1:5000/api/orders/checkout",
        {
          headers: {
            Authorization:
              `Bearer ${token}`
          }
        }
      )

    console.log(response.data)

    this.items = response.data.items
    this.total = response.data.total_amount
    this.addresses = response.data.addresses

  } catch (error) {
  console.log(error.response.data)
}

},

  methods: {
    async placeOrder() {

      if (!this.selectedAddress) {
        alert("Please select an address");
        return;
      }

      try {

        const token =
          localStorage.getItem("shilpsetu_token");

        const response =
          await axios.post(
            "http://127.0.0.1:5000/api/orders/place",
            {
              address_id:
                this.selectedAddress
            },
            {
              headers: {
                Authorization:
                  `Bearer ${token}`
              }
            }
          );

        alert(
          `Order #${response.data.order_id} placed successfully`
        );

        this.$router.push("/orders");

      } catch (error) {
        console.error(error);
      }
    }
  }
};
</script>

<style scoped>
.checkout-page {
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

.page-header p {
  color: #666;
}

.checkout-layout {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
}

.card {
  background: white;
  padding: 24px;
  border-radius: 12px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.08);
}

.cart-item {
  display: flex;
  justify-content: space-between;
  padding: 18px 0;
  border-bottom: 1px solid #eee;
}

.subtotal {
  font-weight: bold;
}

.sidebar select {
  width: 100%;
  padding: 12px;
  margin-top: 12px;
  border-radius: 8px;
}

.total-section {
  margin: 24px 0;
}

.row {
  display: flex;
  justify-content: space-between;
}

.btn-place-order {
  width: 100%;
  background: #8B5A3C;
  color: white;
  border: none;
  padding: 14px;
  border-radius: 8px;
  cursor: pointer;
}

.btn-place-order:hover {
  background: #6B4423;
}
</style>