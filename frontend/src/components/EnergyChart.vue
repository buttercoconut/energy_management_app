<template>
  <div>
    <canvas id="energyChart"></canvas>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import Chart from 'chart.js/auto';

const props = defineProps({
  data: {
    type: Array,
    required: true,
  },
});

const chartRef = ref(null);

onMounted(() => {
  const ctx = document.getElementById('energyChart').getContext('2d');
  chartRef.value = new Chart(ctx, {
    type: 'line',
    data: {
      labels: props.data.map(d => d.timestamp),
      datasets: [
        {
          label: 'Energy Consumption (kWh)',
          data: props.data.map(d => d.value),
          borderColor: 'rgba(75, 192, 192, 1)',
          backgroundColor: 'rgba(75, 192, 192, 0.2)',
          fill: true,
        },
      ],
    },
    options: {
      responsive: true,
      scales: {
        x: {
          type: 'time',
          time: {
            unit: 'hour',
          },
        },
        y: {
          beginAtZero: true,
        },
      },
    },
  });
});
</script>

<style scoped>
canvas {
  max-width: 100%;
}
</style>
