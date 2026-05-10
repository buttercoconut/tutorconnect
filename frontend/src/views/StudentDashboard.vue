<template>
  <div class="student-dashboard">
    <h1>Welcome, {{ studentName }}</h1>
    <TutorCard v-for="tutor in tutors" :key="tutor.id" :tutor="tutor" @book="handleBook" />
  </div>
</template>

<script setup>
import { ref } from 'vue';
import TutorCard from '@/components/TutorCard.vue';

const studentName = ref('John Doe');
const tutors = ref([
  { id: 1, name: 'Alice', subjects: ['Math', 'Physics'], location: 'New York', hourly_rate: 50, rating: 4.8 },
  { id: 2, name: 'Bob', subjects: ['English', 'History'], location: 'Los Angeles', hourly_rate: 45, rating: 4.5 },
]);

function handleBook(tutorId) {
  console.log('Booking tutor', tutorId);
  // Placeholder: navigate to booking page or open modal
}
</script>

<style scoped>
.student-dashboard {
  padding: 1rem;
}
</style>
