<template>
  <div class="lesson-list">
    <h2>Your Lessons</h2>
    <ul>
      <li v-for="lesson in lessons" :key="lesson.id">
        {{ lesson.subject }} - {{ lesson.date }} at {{ lesson.time }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const lessons = ref([]);

onMounted(async () => {
  // Placeholder: fetch lessons from API
  lessons.value = [
    { id: 1, subject: 'Math', date: '2024-05-15', time: '10:00' },
    { id: 2, subject: 'English', date: '2024-05-17', time: '14:00' },
  ];
});
</script>

<style scoped>
.lesson-list {
  padding: 1rem;
}
</style>
