<template>
  <div class="container mt-4">
    <h2>Trek Details</h2>

    <div v-if="loading">
      Loading...
    </div>

    <div v-else-if="trek">
      <h3>{{ trek.name }}</h3>

      <p><strong>Location:</strong> {{ trek.location }}</p>
      <p><strong>Duration:</strong> {{ trek.duration }}</p>
      <p><strong>Difficulty:</strong> {{ trek.difficulty }}</p>
      <p><strong>Status:</strong> {{ trek.status }}</p>
      <p><strong>Start Date:</strong> {{ trek.start_date }}</p>
      <p><strong>End Date:</strong> {{ trek.end_date }}</p>
      <p><strong>Available Slots:</strong> {{ trek.available_slots }}</p>

      <button class="btn btn-secondary mt-3" @click="$router.back()">
        Back
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue"
import { useRoute } from "vue-router"
import api from "../api"

const route = useRoute()

const trek = ref(null)
const loading = ref(true)

const loadTrek = async () => {
  try {
    const res = await api.get(`/trek/${route.params.id}`)
    trek.value = res.data
  } catch (err) {
    console.error(err)
  } finally {
    loading.value = false
  }
}

onMounted(loadTrek)
</script>

<style scoped>
.container {
  max-width: 900px;
}
</style>