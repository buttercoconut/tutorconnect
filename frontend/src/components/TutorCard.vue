<template>
  <div class="tutor-card">
    <h3>{{ tutor.name }}</h3>
    <p>Subjects: {{ tutor.subjects.join(', ') }}</p>
    <p>Location: {{ tutor.location }}</p>
    <p>Hourly Rate: ${{ tutor.hourly_rate }}</p>
    <p>Rating: {{ tutor.rating }} / 5</p>
    <button @click="bookTutor">Book Now</button>
  </div>
</template>

<script setup>
import { defineProps, defineEmits } from 'vue';

const props = defineProps({
  tutor: {
    type: Object,
    required: true,
  },
});

const emit = defineEmits(['book']);

function bookTutor() {
  emit('book', props.tutor.id);
}
</script>

<style scoped>
.tutor-card {
  border: 1px solid #ddd;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}
</style>
