<template>
  <div class="container section">
    <h2 class="section-title">{{ title }}</h2>
    <p class="section-subtitle">Coming soon — Phase 1 development in progress.</p>
    <router-link to="/" class="btn btn-primary">← Back Home</router-link>
  </div>
</template>
<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
const route = useRoute()
const title = computed(() => route.name)
</script>
