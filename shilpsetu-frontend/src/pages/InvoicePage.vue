<template>

<div class="invoice-page">

  <div class="container">

    <div
      v-if="invoice"
      class="invoice-card"
    >
      <div class="brand">
  <h2>ShilpSetu</h2>
  <p>Connecting Artisans with the World</p>
</div>
      <div class="invoice-header">

        <div>

          <h1>
            Invoice
          </h1>

          <p>
            {{ invoice.invoice_number }}
          </p>

        </div>

        <button
          class="btn-primary"
          @click="printInvoice"
        >
          Download Invoice
        </button>

      </div>

      <div class="divider"></div>

      <div class="invoice-grid">

        <div class="info-card">

          <h3>
            Customer Details
          </h3>

          <p>
            <strong>Name:</strong>
            {{ invoice.customer.name }}
          </p>

          <p>
            <strong>Email:</strong>
            {{ invoice.customer.email }}
          </p>

          <p>
            <strong>Phone:</strong>
            {{ invoice.customer.phone }}
          </p>

        </div>

        <div class="info-card">

          <h3>
            Shipping Address
          </h3>

          <p>
            {{ invoice.shipping_address.full_address }}
          </p>

          <p>
            {{ invoice.shipping_address.city }}
          </p>

          <p>
            {{ invoice.shipping_address.state }}
          </p>

          <p>
            {{ invoice.shipping_address.pincode }}
          </p>

        </div>

      </div>

      <div class="order-meta">

        <div>
          <strong>Order ID:</strong>
          #{{ invoice.order_id }}
        </div>

        <div>
          <strong>Date:</strong>
          {{ invoice.date }}
        </div>

        <div>

          <strong>Status:</strong>

          <span class="status-badge">
            {{ invoice.status }}
          </span>

        </div>

      </div>

      <div class="table-wrapper">

        <table>

          <thead>

            <tr>
              <th>Product</th>
              <th>Qty</th>
              <th>Price</th>
              <th>Total</th>
            </tr>

          </thead>

          <tbody>

            <tr
              v-for="item in invoice.items"
              :key="item.product_name"
            >

              <td>
                {{ item.product_name }}
              </td>

              <td>
                {{ item.quantity }}
              </td>

              <td>
                ₹{{ item.price }}
              </td>

              <td>
                ₹{{ item.subtotal }}
              </td>

            </tr>

          </tbody>

        </table>

      </div>

      <div class="summary">

        <div class="summary-card">

          <p>
            Payment Status:
            <span class="payment-status">
              {{ invoice.payment_status }}
            </span>
          </p>

          <h2>
            Grand Total
          </h2>

          <h1>
            ₹{{ invoice.total_amount }}
          </h1>

        </div>

      </div>

    </div>

  </div>

</div>

</template>

<script setup>

import {
  ref,
  onMounted
} from "vue"

import {
  useRoute
} from "vue-router"

import api from "@/services/api"

const route = useRoute()

const invoice = ref(null)

const fetchInvoice =
async () => {

  const res =
    await api.get(
      `/invoices/${route.params.id}`
    )

  invoice.value =
    res.data
}

const printInvoice = () => {

  window.print()

}

onMounted(() => {

  fetchInvoice()

})

</script>

<style scoped>

.invoice-page{
  min-height:100vh;
  background:#f8f6f3;
  padding:40px 0;
}

.invoice-card{
  background:white;
  border-radius:20px;
  padding:30px;
  box-shadow:
  0 8px 24px rgba(0,0,0,.08);
}

.invoice-header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  flex-wrap:wrap;
  gap:1rem;
}

.invoice-header h1{
  color:#6b4423;
  margin:0;
}

.invoice-header p{
  color:#888;
}

.divider{
  height:1px;
  background:#eee;
  margin:25px 0;
}

.invoice-grid{
  display:grid;
  grid-template-columns:
  repeat(auto-fit,minmax(300px,1fr));
  gap:20px;
  margin-bottom:25px;
}

.info-card{
  background:#faf8f5;
  border-radius:16px;
  padding:20px;
}

.info-card h3{
  color:#6b4423;
  margin-bottom:12px;
}

.order-meta{
  display:flex;
  justify-content:space-between;
  flex-wrap:wrap;
  gap:15px;
  margin-bottom:25px;
}

.status-badge{
  background:#efe6df;
  color:#6b4423;
  padding:6px 12px;
  border-radius:20px;
  font-size:.9rem;
}

.table-wrapper{
  overflow-x:auto;
}

table{
  width:100%;
  border-collapse:collapse;
}

thead{
  background:#6b4423;
  color:white;
}

th,
td{
  padding:14px;
  text-align:left;
}

tbody tr{
  border-bottom:1px solid #eee;
}

tbody tr:hover{
  background:#faf8f5;
}

.summary{
  display:flex;
  justify-content:flex-end;
  margin-top:30px;
}

.summary-card{
  background:#faf8f5;
  border-radius:18px;
  padding:25px;
  min-width:280px;
  text-align:center;
}

.summary-card h2{
  color:#6b4423;
  margin-top:15px;
}

.summary-card h1{
  color:#8b5a3c;
  margin-top:10px;
}

.payment-status{
  font-weight:600;
  color:#2e7d32;
}

.btn-primary{
  border:none;
  background:#8b5a3c;
  color:white;
  padding:12px 20px;
  border-radius:12px;
  cursor:pointer;
  font-weight:600;
}

.btn-primary:hover{
  opacity:.9;
}

@media(max-width:768px){

  .invoice-header{
    flex-direction:column;
    align-items:flex-start;
  }

  .summary{
    justify-content:center;
  }

}

@media print{

  .btn-primary{
    display:none;
  }

  .invoice-page{
    background:white;
  }

}

</style>