<template>
  <div class="product-page">

    <div class="container">

      <div class="page-header">
        <h1>Product Details</h1>
        <p>Discover authentic handmade craftsmanship</p>
      </div>

      <div
        v-if="loading"
        class="card detail-card"
      >
        Loading product...
      </div>

      <div
        v-else-if="product"
        class="card detail-card"
      >

        <div class="product-layout">

          <div class="image-section">

            <img
              :src="product.image_url || placeholder"
              class="product-image"
            />

          </div>

          <div class="info-section">

            <span class="category-badge">
              {{ product.category }}
            </span>

            <h2>
              {{ product.name }}
            </h2>

            <p class="price">
              ₹{{ product.price }}
            </p>

            <p class="description">
              {{ product.description }}
            </p>

            <div class="stock">

              <span
                v-if="product.stock > 0"
                class="in-stock"
              >
                In Stock ({{ product.stock }})
              </span>

              <span
                v-else
                class="out-stock"
              >
                Out of Stock
              </span>

            </div>

            <div class="rating">

              ⭐ {{ reviewSummary.rating }}

              ({{ reviewSummary.review_count }}
              reviews)

            </div>
            <router-link to="/products" class="btn btn-primary">Back to Products</router-link>
            <br>
            <br>
            <button
              class="btn btn-primary"
              @click="addToCart"
            >
              Add To Cart
            </button>
            <br><br>

            <button
              class="wishlist-btn"
              @click.stop="
                handleWishlist(product.id)
              "
            >
              🤍
            </button>

            <router-link to="/cart" class="btn btn-primary">Proceed to Cart</router-link>


          </div>

        </div>

      </div>

      <div
        v-if="product"
        class="divider"
      >
        Artisan Information
      </div>

      <div
        v-if="product"
        class="card artisan-card"
      >

        <div class="artisan-section">

          <img
            :src="
              product.artisan.profile_image
              || placeholder
            "
            class="artisan-image"
          />

          <div>

            <h3>
              {{ product.artisan.full_name }}
            </h3>

            <p>
              {{ product.artisan.specialization }}
            </p>

            <span
              v-if="
                product.artisan.verified
              "
              class="badge badge-verified"
            >
              ✓ Verified Artisan
            </span>

          </div>

        </div>

      </div>
      <div
  v-if="reviews.length"
  class="card reviews-card"
>

  <div class="reviews-header">

    <h2>
      Customer Reviews
    </h2>

    <p>
      See what buyers are saying about this handcrafted product
    </p>

  </div>

  <div
    v-for="review in reviews"
    :key="review.id"
    class="review-item"
  >

    <div class="review-top">

      <div class="review-user">

        <div class="avatar-circle">
          {{ review.customer_name.charAt(0) }}
        </div>

        <div>

          <h4>
            {{ review.customer_name }}
          </h4>

          <small>
            {{ review.created_at }}
          </small>

        </div>

      </div>

      <div class="rating-badge">
        ⭐ {{ review.rating }}/5
      </div>

    </div>

    <p class="review-comment">
      {{ review.comment }}
    </p>

  </div>

</div>
      <div class="card review-form">

  <div class="form-header">

    <h2>
      Share Your Experience
    </h2>

    <p>
      Your feedback helps artisans grow and helps buyers make informed choices.
    </p>

  </div>

  <div class="form-group">

    <label>
      Product Rating
    </label>

    <div class="star-rating">

      <span
        v-for="star in 5"
        :key="star"
        @click="newReview.rating = star"
        class="star"
        :class="{
          active:
          star <= newReview.rating
        }"
      >
        ★
      </span>

    </div>

  </div>

  <div class="form-group">

    <label>
      Your Review
    </label>

    <textarea
      v-model="newReview.comment"
      class="review-textarea"
      placeholder="Tell others what you loved about this handmade product..."
    />

  </div>

  <button
    class="btn-review"
    @click="submitReview"
  >
    Submit Review
  </button>

</div>
    </div>

  </div>
</template>

<script setup>

import axios from "axios"
import { ref, onMounted } from "vue"
import { useRoute } from "vue-router"

const route = useRoute()

const product = ref(null)

const loading = ref(true)

const placeholder =
  "https://via.placeholder.com/500"

const fetchProduct = async () => {

  try {

    const response =
      await axios.get(
        `http://localhost:5000/api/products/${route.params.id}`
      )

    product.value =
      response.data

  } catch (error) {

    console.error(error)

  } finally {

    loading.value = false

  }

}


const addToCart = async () => {

  try {

    const token =
      localStorage.getItem(
        "shilpsetu_token"
      )

    await axios.post(
      "http://localhost:5000/api/cart",
      {
        product_id:
          product.value.id,
        quantity:1
      },
      {
        headers:{
          Authorization:
          `Bearer ${token}`
        }
      }
    )

    alert(
      "Added to cart"
    )

  } catch(error){

    console.error(error)

  }

}

onMounted(async () => {

  await fetchProduct()
  await fetchReviews()
  await fetchReviewSummary()

})

const reviews = ref([])
const fetchReviews = async () => {

  try {

    const res =
      await axios.get(
        `http://localhost:5000/api/reviews/product/${route.params.id}`
      )

    reviews.value =
      res.data

  }

  catch(error){

    console.error(error)

  }

}
const newReview = ref({

  rating: 5,

  comment: ""
})

const submitReview = async () => {

  try {

    const token =
      localStorage.getItem(
        "shilpsetu_token"
      )

    await axios.post(

      "http://localhost:5000/api/reviews/",

      {

        product_id:
        product.value.id,

        rating:
        Number(
          newReview.value.rating
        ),

        comment:
        newReview.value.comment

      },

      {

        headers: {

          Authorization:
          `Bearer ${token}`

        }

      }

    )

    alert(
      "Review submitted successfully"
    )

    newReview.value = {

      rating: 5,

      comment: ""

    }

    await fetchReviews()

  }

  catch(error){

    console.error(error)

    alert(
      error.response?.data?.message ||
      "Failed to submit review"
    )

  }

}

const reviewSummary = ref({

  rating: 0,

  review_count: 0

})
const fetchReviewSummary =
async () => {

  try {

    const res =
      await axios.get(
        `http://localhost:5000/api/reviews/summary/${route.params.id}`
      )

    reviewSummary.value =
      res.data

  }

  catch(error){

    console.error(error)

  }
}

import {
  addToWishlist
} from '@/services/wishlistService'

async function handleWishlist(
  productId
) {

  try {

    await addToWishlist(
      productId
    )

    alert(
      'Added to Wishlist ❤️'
    )

  } catch (err) {

    console.error(err)

  }

}

</script>

<style scoped>

.product-page{
  min-height:100vh;
  background:var(--color-bg);
  padding:40px 0;
}
.wishlist-btn {

  width: 42px;

  height: 42px;

  border: none;

  border-radius: 50%;

  cursor: pointer;

  background: white;

  box-shadow:
    0 2px 10px
    rgba(0,0,0,.1);

  transition: .3s;
}

.wishlist-btn:hover {

  transform: scale(1.1);

}

.page-header{
  text-align:center;
  margin-bottom:40px;
}

.page-header p{
  color:var(--color-text-muted);
}

.detail-card{
  padding:30px;
}

.product-layout{
  display:flex;
  gap:40px;
}

.image-section{
  flex:1;
}

.product-image{
  width:100%;
  border-radius:16px;
  object-fit:cover;
}

.info-section{
  flex:1;
}

.category-badge{
  background:var(--color-primary-light);
  padding:8px 14px;
  border-radius:20px;
  display:inline-block;
  margin-bottom:15px;
}

.price{
  font-size:2rem;
  font-weight:700;
  color:var(--color-primary);
  margin:20px 0;
}

.description{
  line-height:1.7;
  margin-bottom:20px;
}

.stock{
  margin-bottom:16px;
}

.in-stock{
  color:#2e7d32;
  font-weight:600;
}

.out-stock{
  color:#d32f2f;
  font-weight:600;
}

.rating{
  margin-bottom:25px;
}

.artisan-card{
  padding:30px;
}

.artisan-section{
  display:flex;
  align-items:center;
  gap:20px;
}

.artisan-image{
  width:90px;
  height:90px;
  border-radius:50%;
  object-fit:cover;
}

@media(max-width:768px){

  .product-layout{
    flex-direction:column;
  }

  .artisan-section{
    flex-direction:column;
    text-align:center;
  }

}
.product-link{
  text-decoration:none;
  color:inherit;
}

.product-link h3:hover{
  color:var(--color-primary);
}

.product-image{
  cursor:pointer;
  transition:.3s;
}

.product-image:hover{
  transform:scale(1.05);
}
.reviews-card{
  margin-top:40px;
  padding:30px;
}

.reviews-header{
  margin-bottom:25px;
}

.reviews-header h2{
  color:#6b4423;
  margin-bottom:6px;
}

.reviews-header p{
  color:#777;
}

.review-item{
  padding:20px 0;
  border-bottom:1px solid #eee;
}

.review-item:last-child{
  border-bottom:none;
}

.review-top{
  display:flex;
  justify-content:space-between;
  align-items:flex-start;
  gap:20px;
}

.review-user{
  display:flex;
  align-items:center;
  gap:14px;
}

.avatar-circle{
  width:48px;
  height:48px;
  border-radius:50%;
  background:#8b5a3c;
  color:white;
  display:flex;
  align-items:center;
  justify-content:center;
  font-weight:700;
  font-size:1.1rem;
}

.review-user h4{
  margin:0;
  color:#6b4423;
}

.review-user small{
  color:#888;
}

.rating-badge{
  background:#f4ede7;
  color:#6b4423;
  padding:8px 14px;
  border-radius:20px;
  font-weight:600;
}

.review-comment{
  margin-top:15px;
  color:#555;
  line-height:1.7;
}

.review-form{
  margin-top:35px;
  padding:30px;
}

.form-header{
  margin-bottom:25px;
}

.form-header h2{
  color:#6b4423;
  margin-bottom:6px;
}

.form-header p{
  color:#777;
}

.form-group{
  margin-bottom:22px;
}

.form-group label{
  display:block;
  margin-bottom:10px;
  font-weight:600;
  color:#6b4423;
}

.star-rating{
  display:flex;
  gap:8px;
}

.star{
  font-size:2rem;
  cursor:pointer;
  color:#d0d0d0;
  transition:.2s;
}

.star:hover{
  transform:scale(1.1);
}

.star.active{
  color:#f4b400;
}

.review-textarea{
  width:100%;
  min-height:130px;
  padding:14px;
  border:1px solid #ddd;
  border-radius:14px;
  resize:vertical;
  font-size:1rem;
}

.review-textarea:focus{
  outline:none;
  border-color:#8b5a3c;
  box-shadow:
  0 0 0 3px rgba(139,90,60,.15);
}

.btn-review{
  background:#8b5a3c;
  color:white;
  border:none;
  padding:12px 24px;
  border-radius:12px;
  font-weight:600;
  cursor:pointer;
  transition:.3s;
}

.btn-review:hover{
  opacity:.9;
  transform:translateY(-2px);
}
</style>