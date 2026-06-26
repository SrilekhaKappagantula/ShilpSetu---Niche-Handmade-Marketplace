import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useCartStore = defineStore('cart', () => {
  const items = ref(JSON.parse(localStorage.getItem('shilpsetu_cart') || '[]'))

  const totalItems  = computed(() => items.value.reduce((sum, i) => sum + i.quantity, 0))
  const totalAmount = computed(() => items.value.reduce((sum, i) => sum + i.price * i.quantity, 0))

  function saveCart() {
    localStorage.setItem('shilpsetu_cart', JSON.stringify(items.value))
  }

  function addToCart(product, quantity = 1) {
    const existing = items.value.find(i => i.id === product.id)
    if (existing) {
      existing.quantity += quantity
    } else {
      items.value.push({ ...product, quantity })
    }
    saveCart()
  }

  function removeFromCart(productId) {
    items.value = items.value.filter(i => i.id !== productId)
    saveCart()
  }

  function updateQuantity(productId, quantity) {
    const item = items.value.find(i => i.id === productId)
    if (item) {
      item.quantity = quantity
      if (quantity <= 0) removeFromCart(productId)
    }
    saveCart()
  }

  function clearCart() {
    items.value = []
    saveCart()
  }

  return { items, totalItems, totalAmount, addToCart, removeFromCart, updateQuantity, clearCart }
})
