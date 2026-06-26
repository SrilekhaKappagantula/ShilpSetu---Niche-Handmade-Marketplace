<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/context/authStore'

const router = useRouter()
const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  error.value = ''
  loading.value = true

  try {

    await authStore.login(
      email.value,
      password.value
    )

    const role =
      authStore.user?.role

    if (role === 'admin') {

      router.push(
        '/admin/dashboard'
      )

    }
    else if (role === 'artisan') {

      router.push(
        '/artisan/dashboard'
      )

    }
    else {

      router.push('/')
    }

  }
  catch (err) {

    error.value =
      err.response?.data?.message ||
      'Login failed. Please check your credentials.'

  }
  finally {

    loading.value = false

  }
}
</script>

<template>
  <div class="login-page">

    <!-- Left decorative panel -->
    <div class="login-panel">
      <div class="panel-content">
        <div class="brand">
          <div class="brand-icon">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 2L2 7l10 5 10-5-10-5z"/>
              <path d="M2 17l10 5 10-5"/>
              <path d="M2 12l10 5 10-5"/>
            </svg>
          </div>
          <span class="brand-name">ShilpSetu</span>
        </div>

        <div class="panel-text">
          <h1 class="panel-heading">Where craft<br><em>meets community</em></h1>
          <p class="panel-sub">Discover handcrafted treasures from artisans across India. Every piece carries a story of skill, tradition, and heart.</p>
        </div>

        <div class="panel-tags">
          <span class="panel-tag">🧵 Handwoven</span>
          <span class="panel-tag">🪵 Woodcraft</span>
          <span class="panel-tag">🏺 Pottery</span>
        </div>
      </div>

      <!-- Decorative circles -->
      <div class="deco-circle deco-circle--top"></div>
      <div class="deco-circle deco-circle--bottom"></div>
    </div>

    <!-- Right form panel -->
    <div class="login-form-panel">
      <div class="form-inner">

        <div class="form-header">
          <h2 class="form-title">Welcome back</h2>
          <p class="form-subtitle">Sign in to your ShilpSetu account</p>
        </div>

        <form @submit.prevent="handleLogin" class="form" novalidate>

          <!-- Email -->
          <div class="field">
            <label for="email" class="label">Email address</label>
            <div class="input-wrap">
              <svg class="input-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <rect x="2" y="4" width="20" height="16" rx="2"/>
                <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>
              </svg>
              <input
                id="email"
                v-model="email"
                type="email"
                class="input"
                placeholder="you@example.com"
                autocomplete="email"
                required
              />
            </div>
          </div>

          <!-- Password -->
          <div class="field">
            <div class="label-row">
              <label for="password" class="label">Password</label>
              <a href="/forgot-password" class="forgot-link">Forgot password?</a>
            </div>
            <div class="input-wrap">
              <svg class="input-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <rect x="3" y="11" width="18" height="11" rx="2"/>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
              </svg>
              <input
                id="password"
                v-model="password"
                :type="showPassword ? 'text' : 'password'"
                class="input"
                placeholder="Enter your password"
                autocomplete="current-password"
                required
              />
              <button
                type="button"
                class="eye-btn"
                :aria-label="showPassword ? 'Hide password' : 'Show password'"
                @click="showPassword = !showPassword"
              >
                <!-- Eye open -->
                <svg v-if="!showPassword" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                  <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/>
                  <circle cx="12" cy="12" r="3"/>
                </svg>
                <!-- Eye closed -->
                <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                  <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/>
                  <path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/>
                  <path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/>
                  <line x1="2" y1="2" x2="22" y2="22"/>
                </svg>
              </button>
            </div>
          </div>

          <!-- Error message -->
          <div v-if="error" class="error-msg" role="alert">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"/>
              <line x1="12" y1="8" x2="12" y2="12"/>
              <line x1="12" y1="16" x2="12.01" y2="16"/>
            </svg>
            {{ error }}
          </div>

          <!-- Submit -->
          <button type="submit" class="btn btn-primary submit-btn" :disabled="loading">
            <span v-if="loading" class="spinner"></span>
            <span v-else>Sign in</span>
          </button>

        </form>

        <div class="divider">
          <span>or</span>
        </div>

        <p class="signup-prompt">
          New to ShilpSetu?
          <router-link to="/register" class="signup-link">Create an account</router-link>
        </p>

      </div>
    </div>

  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Nunito:wght@400;500;600&display=swap');

/* ── Page Layout ── */
.login-page {
  min-height: 100vh;
  display: flex;
  background: var(--color-bg);
  font-family: var(--font-body);
}

/* ── Left Decorative Panel ── */
.login-panel {
  width: 44%;
  background: var(--color-bg-dark);
  position: relative;
  overflow: hidden;
  display: flex;
  align-items: center;
  padding: 3rem;
}

.panel-content {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
}

.brand-icon {
  width: 40px;
  height: 40px;
  background: var(--color-accent);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
}

.brand-name {
  font-family: var(--font-display);
  font-size: 1.4rem;
  color: var(--color-text-on-dark);
  letter-spacing: 0.02em;
}

.panel-heading {
  font-family: var(--font-display);
  font-size: clamp(1.8rem, 3vw, 2.4rem);
  font-weight: 600;
  color: var(--color-text-on-dark);
  line-height: 1.3;
}

.panel-heading em {
  font-style: italic;
  color: var(--color-gold-light);
}

.panel-sub {
  font-size: 0.9rem;
  color: var(--color-gold);
  line-height: 1.7;
  margin-top: 0.75rem;
}

.panel-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.panel-tag {
  font-size: 0.78rem;
  padding: 5px 12px;
  background: rgba(249, 244, 238, 0.08);
  color: var(--color-gold-light);
  border: 1px solid rgba(184, 160, 122, 0.25);
  border-radius: var(--radius-pill);
}

/* Decorative circles */
.deco-circle {
  position: absolute;
  border-radius: 50%;
  z-index: 1;
}

.deco-circle--top {
  width: 260px;
  height: 260px;
  top: -80px;
  right: -80px;
  background: var(--color-brown);
  opacity: 0.3;
}

.deco-circle--bottom {
  width: 180px;
  height: 180px;
  bottom: -50px;
  left: -50px;
  background: var(--color-accent-dark);
  opacity: 0.2;
}

/* ── Right Form Panel ── */
.login-form-panel {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}

.form-inner {
  width: 100%;
  max-width: 400px;
}

.form-header {
  margin-bottom: 2rem;
}

.form-title {
  font-family: var(--font-display);
  font-size: 1.8rem;
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: 4px;
}

.form-subtitle {
  font-size: 0.9rem;
  color: var(--color-text-muted);
}

/* ── Fields ── */
.form {
  display: flex;
  flex-direction: column;
  gap: 1.1rem;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.label {
  font-size: 0.78rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--color-text-secondary);
}

.label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.forgot-link {
  font-size: 0.78rem;
  color: var(--color-accent);
  text-decoration: none;
  transition: color var(--transition-fast);
}

.forgot-link:hover {
  color: var(--color-accent-dark);
}

.input-wrap {
  position: relative;
}

.input-icon {
  position: absolute;
  left: 13px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--color-gold);
  pointer-events: none;
}

.input {
  width: 100%;
  padding: 11px 42px 11px 42px;
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-md);
  font-family: var(--font-body);
  font-size: 0.95rem;
  background: var(--color-bg-card);
  color: var(--color-text-primary);
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast);
  outline: none;
}

.input::placeholder {
  color: var(--color-gold);
  opacity: 0.7;
}

.input:focus {
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(27, 107, 90, 0.1);
}

.eye-btn {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  cursor: pointer;
  color: var(--color-gold);
  padding: 2px;
  display: flex;
  align-items: center;
  transition: color var(--transition-fast);
}

.eye-btn:hover {
  color: var(--color-text-secondary);
}

/* ── Error ── */
.error-msg {
  display: flex;
  align-items: center;
  gap: 7px;
  padding: 10px 14px;
  background: #fdf0f0;
  border: 1px solid #f5c6c6;
  border-radius: var(--radius-md);
  color: var(--color-error);
  font-size: 0.85rem;
}

/* ── Submit button ── */
.submit-btn {
  width: 100%;
  padding: 13px;
  border-radius: var(--radius-pill);
  font-size: 0.95rem;
  font-weight: 600;
  background: var(--color-primary);
  color: #fff;
  border: none;
  cursor: pointer;
  transition: background var(--transition-base), transform var(--transition-fast), box-shadow var(--transition-base);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-top: 0.25rem;
}

.submit-btn:hover:not(:disabled) {
  background: var(--color-primary-dark);
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.submit-btn:active:not(:disabled) {
  transform: translateY(0);
}

.submit-btn:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}

/* ── Spinner ── */
.spinner {
  width: 18px;
  height: 18px;
  border: 2px solid rgba(255,255,255,0.4);
  border-top-color: #fff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
  display: inline-block;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* ── Divider ── */
.divider {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 1.25rem 0;
  color: var(--color-gold);
  font-size: 0.8rem;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: var(--color-border-light);
}

/* ── Signup prompt ── */
.signup-prompt {
  text-align: center;
  font-size: 0.88rem;
  color: var(--color-text-secondary);
}

.signup-link {
  color: var(--color-accent);
  font-weight: 600;
  text-decoration: none;
  transition: color var(--transition-fast);
}

.signup-link:hover {
  color: var(--color-accent-dark);
}

/* ── Responsive ── */
@media (max-width: 768px) {
  .login-panel {
    display: none;
  }

  .login-form-panel {
    padding: 2rem 1.25rem;
  }
}
</style>