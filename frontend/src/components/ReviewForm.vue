<template>
  <div class="review-form">
    <h2>Leave a Review</h2>
    <form @submit.prevent="submitReview">
      <label for="rating">Rating (1-5):</label>
      <input type="number" id="rating" v-model.number="rating" min="1" max="5" required />
      <label for="comment">Comment:</label>
      <textarea id="comment" v-model="comment" required />
      <button type="submit">Submit</button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const rating = ref(5);
const comment = ref('');

function submitReview() {
  // Placeholder: send review to API
  console.log('Review submitted:', { rating: rating.value, comment: comment.value });
  rating.value = 5;
  comment.value = '';
}
</script>

<style scoped>
.review-form {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
}
</style>
