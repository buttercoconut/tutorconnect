<template>
  <router-view />
</template>

<script setup>
import { createApp } from 'vue';
import { createRouter, createWebHistory } from 'vue-router';
import StudentDashboard from '@/views/StudentDashboard.vue';
import TutorProfile from '@/views/TutorProfile.vue';

const routes = [
  { path: '/', component: StudentDashboard },
  { path: '/tutor/:id', component: TutorProfile, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

const app = createApp({});
app.use(router);
app.mount('#app');
</script>
