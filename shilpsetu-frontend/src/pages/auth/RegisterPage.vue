<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/context/authStore'

const router = useRouter()
const authStore = useAuthStore()

// ── State ──
const currentStep = ref(1)
const totalSteps = 3
const loading = ref(false)
const error = ref('')
const showPassword = ref(false)
const showConfirm = ref(false)

const form = ref({
  fullName: '',
  email: '',
  phone: '',
  role: '',
  password: '',
  confirmPassword: '',

  //Artisan fields
  bio: '',
  location: '',
  specialization: '',
  yearsExperience: '',
  instagramUrl: '',
  websiteUrl: ''
})

const fieldErrors = ref({
  fullName: '',
  email: '',
  phone: '',
  role: '',
  password: '',
  confirmPassword: '',

  location: '',
  specialization: '',
  yearsExperience: ''
})

// ── Step labels ──
const steps = [
  { number: 1, label: 'Your Info' },
  { number: 2, label: 'Your Role' },
  { number: 3, label: 'Set Password' },
]

// ── Validation ──
const validateStep = (step) => {
  let valid = true
  fieldErrors.value = {
    fullName: '',
    email: '',
    phone: '',
    role: '',
    password: '',
    confirmPassword: '',
    location: '',
    specialization: '',
    yearsExperience: ''
  }

  if (step === 1) {
    if (!form.value.fullName.trim()) {
      fieldErrors.value.fullName = 'Full name is required.'
      valid = false
    }
    const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    if (!emailRe.test(form.value.email)) {
      fieldErrors.value.email = 'Enter a valid email address.'
      valid = false
    }
    const phoneRe = /^[6-9]\d{9}$/
    if (!phoneRe.test(form.value.phone)) {
      fieldErrors.value.phone = 'Enter a valid 10-digit Indian mobile number.'
      valid = false
    }
  }

  if (step === 2) {
    if (!form.value.role) {
      fieldErrors.value.role = 'Please select a role to continue.'
      valid = false
    }
    if (form.value.role === 'artisan') {

      if (!form.value.location.trim()) {
        fieldErrors.value.location = 'Location is required'
        valid = false
      }

      if (!form.value.specialization.trim()) {
        fieldErrors.value.specialization = 'Specialization is required'
        valid = false
      }

      if (!form.value.yearsExperience) {
        fieldErrors.value.yearsExperience =
          'Years of experience is required'
        valid = false
      }
    }
  }

  if (step === 3) {
    if (form.value.password.length < 8) {
      fieldErrors.value.password = 'Password must be at least 8 characters.'
      valid = false
    }
    if (form.value.password !== form.value.confirmPassword) {
      fieldErrors.value.confirmPassword = 'Passwords do not match.'
      valid = false
    }
  }

  return valid
}

const nextStep = () => {
  if (validateStep(currentStep.value)) {
    currentStep.value++
  }
}

const prevStep = () => {
  error.value = ''
  currentStep.value--
}

// ── Password strength ──
const passwordStrength = computed(() => {
  const p = form.value.password
  if (!p) return { score: 0, label: '', color: '' }
  let score = 0
  if (p.length >= 8) score++
  if (/[A-Z]/.test(p)) score++
  if (/[0-9]/.test(p)) score++
  if (/[^A-Za-z0-9]/.test(p)) score++
  const map = [
    { label: '', color: '' },
    { label: 'Weak', color: '#C03030' },
    { label: 'Fair', color: '#C07A1A' },
    { label: 'Good', color: '#2D7A4F' },
    { label: 'Strong', color: '#1B6B5A' },
  ]
  return { score, ...map[score] }
})

// ── Submit ──
const handleRegister = async () => {
  if (!validateStep(3)) return

  loading.value = true
  error.value = ''

  try {
    await authStore.register({
      fullName: form.value.fullName,
      email: form.value.email,
      phone: form.value.phone,
      role: form.value.role,
      password: form.value.password,

      bio: form.value.bio,
      location: form.value.location,
      specialization: form.value.specialization,
      yearsExperience: form.value.yearsExperience,
      instagramUrl: form.value.instagramUrl,
      websiteUrl: form.value.websiteUrl
    })

    router.push('/login')
  } catch (err) {
    error.value =
      err.response?.data?.message ||
      err.message ||
      'Registration failed'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="register-page">

    <!-- Left Panel -->
    <div class="register-panel">
      <div class="panel-content">
        <div class="brand">
          <div class="brand-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 2L2 7l10 5 10-5-10-5z"/>
              <path d="M2 17l10 5 10-5"/>
              <path d="M2 12l10 5 10-5"/>
            </svg>
          </div>
          <span class="brand-name">ShilpSetu</span>
        </div>

        <div class="panel-text">
          <h1 class="panel-heading">Join a community<br><em>of craftspeople</em></h1>
          <p class="panel-sub">Connect with thousands of artisans and buyers across India. Share your craft or find something truly handmade.</p>
        </div>

        <!-- Step progress on panel -->
        <div class="panel-steps">
          <div
            v-for="step in steps"
            :key="step.number"
            class="panel-step"
            :class="{ active: currentStep >= step.number }"
          >
            <div class="panel-step-dot">
              <svg v-if="currentStep > step.number" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3">
                <polyline points="20 6 9 17 4 12"/>
              </svg>
              <span v-else>{{ step.number }}</span>
            </div>
            <span class="panel-step-label">{{ step.label }}</span>
          </div>
        </div>
      </div>

      <div class="deco-circle deco-circle--top"></div>
      <div class="deco-circle deco-circle--bottom"></div>
    </div>

    <!-- Right Form Panel -->
    <div class="register-form-panel">
      <div class="form-inner">

        <!-- Step indicator (mobile) -->
        <div class="step-indicator">
          <span class="step-count">Step {{ currentStep }} of {{ totalSteps }}</span>
          <div class="step-bar">
            <div class="step-bar-fill" :style="{ width: (currentStep / totalSteps * 100) + '%' }"></div>
          </div>
        </div>

        <!-- ── STEP 1: Personal Info ── -->
        <transition name="slide" mode="out-in">
          <div v-if="currentStep === 1" key="step1">
            <div class="form-header">
              <h2 class="form-title">Tell us about you</h2>
              <p class="form-subtitle">Enter your basic contact details</p>
            </div>

            <div class="form">
              <!-- Full Name -->
              <div class="field">
                <label for="fullName" class="label">Full name</label>
                <div class="input-wrap">
                  <svg class="input-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                    <circle cx="12" cy="7" r="4"/>
                  </svg>
                  <input id="fullName" v-model="form.fullName" type="text" class="input" :class="{ 'input--error': fieldErrors.fullName }" placeholder="Ramesh Kumar" autocomplete="name" />
                </div>
                <span v-if="fieldErrors.fullName" class="field-error">{{ fieldErrors.fullName }}</span>
              </div>

              <!-- Email -->
              <div class="field">
                <label for="email" class="label">Email address</label>
                <div class="input-wrap">
                  <svg class="input-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <rect x="2" y="4" width="20" height="16" rx="2"/>
                    <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>
                  </svg>
                  <input id="email" v-model="form.email" type="email" class="input" :class="{ 'input--error': fieldErrors.email }" placeholder="you@example.com" autocomplete="email" />
                </div>
                <span v-if="fieldErrors.email" class="field-error">{{ fieldErrors.email }}</span>
              </div>

              <!-- Phone -->
              <div class="field">
                <label for="phone" class="label">Phone number</label>
                <div class="input-wrap">
                  <svg class="input-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12 19.79 19.79 0 0 1 1.61 3.35 2 2 0 0 1 3.6 1.16h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.91 8.82a16 16 0 0 0 6.29 6.29l.91-.91a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>
                  </svg>
                  <input id="phone" v-model="form.phone" type="tel" class="input" :class="{ 'input--error': fieldErrors.phone }" placeholder="98XXXXXXXX" maxlength="10" autocomplete="tel" />
                </div>
                <span v-if="fieldErrors.phone" class="field-error">{{ fieldErrors.phone }}</span>
              </div>

              <button type="button" class="submit-btn" @click="nextStep">
                Continue
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                  <path d="M5 12h14M12 5l7 7-7 7"/>
                </svg>
              </button>
            </div>
          </div>
        </transition>

        <!-- ── STEP 2: Role Selection ── -->
        <transition name="slide" mode="out-in">
          <div v-if="currentStep === 2" key="step2">
            <div class="form-header">
              <h2 class="form-title">Who are you?</h2>
              <p class="form-subtitle">Choose how you'll use ShilpSetu</p>
            </div>

            <div class="form">
              <div class="role-cards">
                <!-- Artisan -->
                <button
                  type="button"
                  class="role-card"
                  :class="{ selected: form.role === 'artisan' }"
                  @click="form.role = 'artisan'"
                >
                  <div class="role-icon">🧵</div>
                  <div class="role-info">
                    <span class="role-name">Artisan</span>
                    <span class="role-desc">I create and sell handcrafted products</span>
                  </div>
                  <div class="role-check">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                      <polyline points="20 6 9 17 4 12"/>
                    </svg>
                  </div>
                </button>

                <!-- Buyer -->
                <button
                  type="button"
                  class="role-card"
                  :class="{ selected: form.role === 'buyer' }"
                  @click="form.role = 'buyer'"
                >
                  <div class="role-icon">🛍️</div>
                  <div class="role-info">
                    <span class="role-name">Buyer</span>
                    <span class="role-desc">I discover and purchase handmade crafts</span>
                  </div>
                  <div class="role-check">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                      <polyline points="20 6 9 17 4 12"/>
                    </svg>
                  </div>
                </button>
              </div>

              <span v-if="fieldErrors.role" class="field-error" style="margin-top: -0.5rem;">{{ fieldErrors.role }}</span>
              <div v-if="form.role === 'artisan'" class="artisan-fields">
                <div class="field">
                  <label class="label">Bio</label>
                  <textarea
                    v-model="form.bio"
                    class="input"
                    placeholder="Tell buyers about yourself"
                  ></textarea>
                </div>

                <div class="field">
                  <label class="label">Location</label>
                  <input
                    v-model="form.location"
                    type="text"
                    class="input"
                    placeholder="Hyderabad"
                  />
                </div>

                <div class="field">
                  <label class="label">Specialization</label>
                  <input
                    v-model="form.specialization"
                    type="text"
                    class="input"
                    placeholder="Pottery, Handloom, Wood Craft"
                  />
                </div>

                <div class="field">
                  <label class="label">Years of Experience</label>
                  <input
                    v-model="form.yearsExperience"
                    type="number"
                    class="input"
                    min="0"
                  />
                </div>

                <div class="field">
                  <label class="label">Instagram URL</label>
                  <input
                    v-model="form.instagramUrl"
                    type="url"
                    class="input"
                  />
                </div>

                <div class="field">
                  <label class="label">Website URL</label>
                  <input
                    v-model="form.websiteUrl"
                    type="url"
                    class="input"
                  />
                </div>

              </div>
              <div class="nav-row">
                <button type="button" class="back-btn" @click="prevStep">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <path d="M19 12H5M12 19l-7-7 7-7"/>
                  </svg>
                  Back
                </button>
                <button type="button" class="submit-btn nav-next" @click="nextStep">
                  Continue
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                    <path d="M5 12h14M12 5l7 7-7 7"/>
                  </svg>
                </button>
              </div>
            </div>
          </div>
        </transition>

        <!-- ── STEP 3: Password ── -->
        <transition name="slide" mode="out-in">
          <div v-if="currentStep === 3" key="step3">
            <div class="form-header">
              <h2 class="form-title">Secure your account</h2>
              <p class="form-subtitle">Choose a strong password</p>
            </div>

            <div class="form">
              <!-- Password -->
              <div class="field">
                <label for="password" class="label">Password</label>
                <div class="input-wrap">
                  <svg class="input-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <rect x="3" y="11" width="18" height="11" rx="2"/>
                    <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
                  </svg>
                  <input id="password" v-model="form.password" :type="showPassword ? 'text' : 'password'" class="input" :class="{ 'input--error': fieldErrors.password }" placeholder="Min. 8 characters" autocomplete="new-password" />
                  <button type="button" class="eye-btn" :aria-label="showPassword ? 'Hide password' : 'Show password'" @click="showPassword = !showPassword">
                    <svg v-if="!showPassword" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
                    <svg v-else width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" y1="2" x2="22" y2="22"/></svg>
                  </button>
                </div>
                <!-- Strength bar -->
                <div v-if="form.password" class="strength-bar-wrap">
                  <div class="strength-bar">
                    <div
                      class="strength-bar-fill"
                      :style="{ width: (passwordStrength.score / 4 * 100) + '%', background: passwordStrength.color }"
                    ></div>
                  </div>
                  <span class="strength-label" :style="{ color: passwordStrength.color }">{{ passwordStrength.label }}</span>
                </div>
                <span v-if="fieldErrors.password" class="field-error">{{ fieldErrors.password }}</span>
              </div>

              <!-- Confirm Password -->
              <div class="field">
                <label for="confirmPassword" class="label">Confirm password</label>
                <div class="input-wrap">
                  <svg class="input-icon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                  </svg>
                  <input id="confirmPassword" v-model="form.confirmPassword" :type="showConfirm ? 'text' : 'password'" class="input" :class="{ 'input--error': fieldErrors.confirmPassword }" placeholder="Re-enter your password" autocomplete="new-password" />
                  <button type="button" class="eye-btn" :aria-label="showConfirm ? 'Hide' : 'Show'" @click="showConfirm = !showConfirm">
                    <svg v-if="!showConfirm" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
                    <svg v-else width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9.88 9.88a3 3 0 1 0 4.24 4.24"/><path d="M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68"/><path d="M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61"/><line x1="2" y1="2" x2="22" y2="22"/></svg>
                  </button>
                </div>
                <span v-if="fieldErrors.confirmPassword" class="field-error">{{ fieldErrors.confirmPassword }}</span>
              </div>

              <!-- Global error -->
              <div v-if="error" class="error-msg" role="alert">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                {{ error }}
              </div>

              <div class="nav-row">
                <button type="button" class="back-btn" @click="prevStep">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
                  Back
                </button>
                <button type="button" class="submit-btn nav-next" :disabled="loading" @click="handleRegister">
                  <span v-if="loading" class="spinner"></span>
                  <span v-else>Create account</span>
                </button>
              </div>
            </div>
          </div>
        </transition>

        <div class="divider"><span>or</span></div>
        <p class="login-prompt">
          Already have an account?
          <router-link to="/login" class="login-link">Sign in</router-link>
        </p>

      </div>
    </div>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Nunito:wght@400;500;600&display=swap');

/* ── Page Layout ── */
.register-page {
  min-height: 100vh;
  display: flex;
  background: var(--color-bg);
  font-family: var(--font-body);
}

/* ── Left Panel ── */
.register-panel {
  width: 40%;
  background: var(--color-bg-dark);
  position: relative;
  overflow: hidden;
  display: flex;
  align-items: center;
  padding: 3rem 2.5rem;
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
  width: 38px;
  height: 38px;
  background: var(--color-accent);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
}

.brand-name {
  font-family: var(--font-display);
  font-size: 1.35rem;
  color: var(--color-text-on-dark);
  letter-spacing: 0.02em;
}

.panel-heading {
  font-family: var(--font-display);
  font-size: clamp(1.6rem, 2.8vw, 2.2rem);
  font-weight: 600;
  color: var(--color-text-on-dark);
  line-height: 1.3;
}

.panel-heading em {
  font-style: italic;
  color: var(--color-gold-light);
}

.panel-sub {
  font-size: 0.875rem;
  color: var(--color-gold);
  line-height: 1.7;
  margin-top: 0.6rem;
}

/* Panel step tracker */
.panel-steps {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 0.5rem;
}

.panel-step {
  display: flex;
  align-items: center;
  gap: 12px;
  opacity: 0.4;
  transition: opacity var(--transition-base);
}

.panel-step.active {
  opacity: 1;
}

.panel-step-dot {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  border: 1.5px solid var(--color-gold-light);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--color-gold-light);
  flex-shrink: 0;
  transition: background var(--transition-base), color var(--transition-base);
}

.panel-step.active .panel-step-dot {
  background: var(--color-accent);
  border-color: var(--color-accent);
  color: #fff;
}

.panel-step-label {
  font-size: 0.85rem;
  color: var(--color-gold-light);
}

.deco-circle {
  position: absolute;
  border-radius: 50%;
  z-index: 1;
}

.deco-circle--top {
  width: 240px;
  height: 240px;
  top: -70px;
  right: -70px;
  background: var(--color-brown);
  opacity: 0.28;
}

.deco-circle--bottom {
  width: 160px;
  height: 160px;
  bottom: -45px;
  left: -45px;
  background: var(--color-accent-dark);
  opacity: 0.18;
}

/* ── Right Form Panel ── */
.register-form-panel {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2.5rem 2rem;
  overflow-y: auto;
}

.form-inner {
  width: 100%;
  max-width: 400px;
}

/* Mobile step bar */
.step-indicator {
  margin-bottom: 1.75rem;
}

.step-count {
  font-size: 0.78rem;
  color: var(--color-text-muted);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  display: block;
  margin-bottom: 6px;
}

.step-bar {
  height: 4px;
  background: var(--color-border-light);
  border-radius: var(--radius-pill);
  overflow: hidden;
}

.step-bar-fill {
  height: 100%;
  background: var(--color-primary);
  border-radius: var(--radius-pill);
  transition: width var(--transition-slow);
}

.form-header {
  margin-bottom: 1.75rem;
}

.form-title {
  font-family: var(--font-display);
  font-size: 1.75rem;
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: 4px;
}

.form-subtitle {
  font-size: 0.88rem;
  color: var(--color-text-muted);
}

/* ── Form fields ── */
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
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  color: var(--color-text-secondary);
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
  font-size: 0.93rem;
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

.input--error {
  border-color: var(--color-error) !important;
  box-shadow: 0 0 0 3px rgba(192, 48, 48, 0.08) !important;
}

.field-error {
  font-size: 0.78rem;
  color: var(--color-error);
  display: flex;
  align-items: center;
  gap: 4px;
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

.eye-btn:hover { color: var(--color-text-secondary); }

/* Password strength */
.strength-bar-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 2px;
}

.strength-bar {
  flex: 1;
  height: 4px;
  background: var(--color-border-light);
  border-radius: var(--radius-pill);
  overflow: hidden;
}

.strength-bar-fill {
  height: 100%;
  border-radius: var(--radius-pill);
  transition: width var(--transition-base), background var(--transition-base);
}

.strength-label {
  font-size: 0.75rem;
  font-weight: 600;
  min-width: 40px;
}

/* ── Role cards ── */
.role-cards {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.role-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 16px 18px;
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-lg);
  background: var(--color-bg-card);
  cursor: pointer;
  text-align: left;
  transition: border-color var(--transition-fast), box-shadow var(--transition-fast), background var(--transition-fast);
  position: relative;
}

.role-card:hover {
  border-color: var(--color-primary-light);
  box-shadow: var(--shadow-sm);
}

.role-card.selected {
  border-color: var(--color-primary);
  background: #EAF4F0;
  box-shadow: 0 0 0 3px rgba(27, 107, 90, 0.1);
}

.role-icon {
  font-size: 1.6rem;
  flex-shrink: 0;
}

.role-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.role-name {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--color-text-primary);
}

.role-desc {
  font-size: 0.8rem;
  color: var(--color-text-muted);
}

.role-check {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 1.5px solid var(--color-border);
  display: flex;
  align-items: center;
  justify-content: center;
  color: transparent;
  transition: all var(--transition-fast);
  flex-shrink: 0;
}

.role-card.selected .role-check {
  background: var(--color-primary);
  border-color: var(--color-primary);
  color: #fff;
}

/* ── Navigation ── */
.nav-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 0.25rem;
}

.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 11px 20px;
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-pill);
  font-family: var(--font-body);
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--color-text-secondary);
  background: transparent;
  cursor: pointer;
  transition: all var(--transition-fast);
}

.back-btn:hover {
  background: var(--color-bg-muted);
  border-color: var(--color-gold);
}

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
}

.submit-btn.nav-next {
  width: auto;
  flex: 1;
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

@keyframes spin { to { transform: rotate(360deg); } }

/* ── Error banner ── */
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

/* ── Bottom links ── */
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

.login-prompt {
  text-align: center;
  font-size: 0.88rem;
  color: var(--color-text-secondary);
}

.login-link {
  color: var(--color-accent);
  font-weight: 600;
  text-decoration: none;
  transition: color var(--transition-fast);
}

.login-link:hover { color: var(--color-accent-dark); }

/* ── Step slide transition ── */
.slide-enter-active,
.slide-leave-active {
  transition: all 0.25s ease;
}

.slide-enter-from {
  opacity: 0;
  transform: translateX(24px);
}

.slide-leave-to {
  opacity: 0;
  transform: translateX(-24px);
}

/* ── Responsive ── */
@media (max-width: 768px) {
  .register-panel { display: none; }
  .register-form-panel { padding: 2rem 1.25rem; }
}
</style>