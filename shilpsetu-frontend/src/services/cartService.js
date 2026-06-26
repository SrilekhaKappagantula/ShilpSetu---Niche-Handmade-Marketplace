import api from "./api"

export default {

  getCart() {
    return api.get("/cart")
  },

  addToCart(productId, quantity = 1) {
    return api.post("/cart/add", {
      product_id: productId,
      quantity
    })
  },

  updateCart(cartId, quantity) {
    return api.put(`/cart/${cartId}`, {
      quantity
    })
  },

  removeFromCart(cartId) {
    return api.delete(`/cart/${cartId}`)
  },

  clearCart() {
    return api.delete("/cart/clear")
  }
}