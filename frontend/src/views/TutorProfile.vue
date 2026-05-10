<template>
  <div class="tutor-profile">
    <h1>{{ tutor.name }}</h1>
    <p>Subjects: {{ tutor.subjects.join(', ') }}</p>
    <p>Location: {{ tutor.location }}</p>
    <p>Hourly Rate: ${{ tutor.hourly_rate }}</p>
    <p>Rating: {{ tutor.rating }} / 5</p>
    <ReviewForm @submit="handleReview" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import ReviewForm from '@/components/ReviewForm.vue';

const tutor = ref({
  id: 1,
  name: 'Alice',
  subjects: ['Math', 'Physics'],
  location: 'New York',
  hourly_rate: 50,
  rating: 4.8,
});

function handleReview(review) {
  console.log('Review received:', review);
}

onMounted(() => {
  // Fetch tutor details from API if needed
});
</script>

<style scoped>
.tutor-profile {
  padding: 1rem;
}
</style>
