import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/services/api'

export const useAuthStore = defineStore('auth', () => {
  const user  = ref(JSON.parse(localStorage.getItem('shilpsetu_user') || 'null'))
  const token = ref(localStorage.getItem('shilpsetu_token') || null)

  const isLoggedIn = computed(() => !!token.value)

  async function login(email, password) {
    const res = await api.post('/auth/login', { email, password })
    token.value = res.data.token
    user.value = {
      ...res.data.user,
      name: res.data.user.full_name
    }
    localStorage.setItem('shilpsetu_token', token.value)
    localStorage.setItem('shilpsetu_user',  JSON.stringify(user.value))
    return res.data
  }

  async function register(payload) {
    const res = await api.post('/auth/register', payload)
    token.value = res.data.token
    user.value  = res.data.user
    localStorage.setItem('shilpsetu_token', token.value)
    localStorage.setItem('shilpsetu_user',  JSON.stringify(user.value))
    return res.data
  }

  function logout() {
    token.value = null
    user.value  = null
    localStorage.removeItem('shilpsetu_token')
    localStorage.removeItem('shilpsetu_user')
  }

  return { user, token, isLoggedIn, login, register, logout }
})
