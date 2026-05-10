<template>
  <router-link to="/dashboard">Dashboard</router-link>
  <router-view />
</template>

<script setup>
import { createRouter, createWebHistory } from 'vue-router';
import Dashboard from '@/views/Dashboard.vue';

const routes = [
  { path: '/dashboard', component: Dashboard },
  { path: '/', redirect: '/dashboard' },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
