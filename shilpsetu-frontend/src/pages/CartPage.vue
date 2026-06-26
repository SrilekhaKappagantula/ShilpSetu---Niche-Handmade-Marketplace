<template>

<div class="cart-page">

  <div class="container">

    <div class="page-header">

      <h1>My Cart</h1>

      <p>
        Review your selected crafts
      </p>

    </div>

    <div
      v-if="cart.items?.length"
      class="cart-layout"
    >

      <div>

        <div
          v-for="item in cart.items"
          :key="item.cart_id"
          class="card cart-card"
        >

                    <router-link
            :to="`/products/${item.product.id}`"
            class="product-link"
          >

            <img
              :src="item.product.image_url"
              class="product-image"
            />

          </router-link>

          <div class="item-info">

            <router-link
              :to="`/products/${item.product.id}`"
              class="product-link"
            >
              <h3>
                {{ item.product.name }}
              </h3>
            </router-link>

            <p>
              ₹{{ item.product.price }}
            </p>

            <div class="quantity-box">

              <button
                @click="
                  updateQty(
                    item,
                    item.quantity - 1
                  )
                "
              >
                -
              </button>

              <span>
                {{ item.quantity }}
              </span>

              <button
                @click="
                  updateQty(
                    item,
                    item.quantity + 1
                  )
                "
              >
                +
              </button>

            </div>

          </div>

          <div>

            <h4>
              ₹{{ item.subtotal }}
            </h4>

            <button
              class="btn-remove"
              @click="
                removeItem(
                  item.cart_id
                )
              "
            >
              Remove
            </button>

          </div>

        </div>

      </div>

      <div
        class="card summary-card"
      >

        <h2>Order Summary</h2>

        <div class="summary-row">

          <span>Total</span>

          <strong>
            ₹{{ cart.total }}
          </strong>

        </div>

        <button
          class="btn btn-primary"
          @click="$router.push('/checkout')"
        >
          Proceed to Checkout
        </button>

      </div>

    </div>

    <div
      v-else
      class="card empty-card"
    >

      Cart is empty

    </div>

  </div>

</div>

</template>

<script setup>

import axios from "axios"
import { ref,onMounted } from "vue"

const cart = ref({})

const loadCart = async () => {

  const token =
    localStorage.getItem(
      "shilpsetu_token"
    )

  const response =
    await axios.get(
      "http://localhost:5000/api/cart",
      {
        headers:{
          Authorization:
          `Bearer ${token}`
        }
      }
    )

  cart.value =
    response.data

}

const updateQty =
async(item,qty)=>{

  if(qty < 1) return

  const token =
    localStorage.getItem(
      "shilpsetu_token"
    )

  await axios.put(
    `http://localhost:5000/api/cart/${item.cart_id}`,
    {
      quantity:qty
    },
    {
      headers:{
        Authorization:
        `Bearer ${token}`
      }
    }
  )

  loadCart()

}

const removeItem =
async(id)=>{

  const token =
    localStorage.getItem(
      "shilpsetu_token"
    )

  await axios.delete(
    `http://localhost:5000/api/cart/${id}`,
    {
      headers:{
        Authorization:
        `Bearer ${token}`
      }
    }
  )

  loadCart()

}

onMounted(loadCart)

</script>

<style scoped>

.cart-page{
  min-height:100vh;
  padding:40px 0;
  background:var(--color-bg);
}

.page-header{
  text-align:center;
  margin-bottom:30px;
}

.cart-layout{
  display:grid;
  grid-template-columns:2fr 1fr;
  gap:30px;
}

.cart-card{
  padding:20px;
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:20px;
}

.product-image{
  width:100px;
  height:100px;
  object-fit:cover;
  border-radius:12px;
}

.item-info{
  flex:1;
  margin-left:20px;
}

.quantity-box{
  display:flex;
  gap:12px;
  align-items:center;
}

.quantity-box button{
  width:32px;
  height:32px;
}

.summary-card{
  padding:25px;
  height:fit-content;
}

.summary-row{
  display:flex;
  justify-content:space-between;
  margin:20px 0;
}

.btn-remove{
  background:none;
  border:none;
  color:red;
  cursor:pointer;
}

.empty-card{
  padding:40px;
  text-align:center;
}

@media(max-width:768px){

  .cart-layout{
    grid-template-columns:1fr;
  }

}

</style>