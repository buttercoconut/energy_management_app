<template>
  <div>
    <h2>Energy Dashboard</h2>
    <EnergyChart :data="energyData" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import EnergyChart from '@/components/EnergyChart.vue';

const energyData = ref([]);

onMounted(async () => {
  // Mock fetch from backend API
  const res = await fetch('/api/energy/latest');
  const json = await res.json();
  energyData.value = json.map(item => ({
    timestamp: item.timestamp,
    value: item.value,
  }));
});
</script>

<style scoped>
h2 {
  margin-bottom: 1rem;
}
</style>
