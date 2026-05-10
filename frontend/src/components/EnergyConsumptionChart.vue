<template>
  <div class="chart-container">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { Chart, LineController, LineElement, PointElement, LinearScale, Title, Tooltip, Legend, CategoryScale } from 'chart.js';
import axios from 'axios';

Chart.register(LineController, LineElement, PointElement, LinearScale, Title, Tooltip, Legend, CategoryScale);

const chartCanvas = ref(null);
const chartInstance = ref(null);

// Fetch energy consumption data from backend API
const fetchData = async () => {
  try {
    const response = await axios.get('/api/energy/consumption');
    return response.data; // Expected format: [{ timestamp: '2024-05-01T00:00:00Z', usage: 120 }, ...]
  } catch (error) {
    console.error('Error fetching energy data:', error);
    return [];
  }
};

const renderChart = (data) => {
  const labels = data.map((d) => new Date(d.timestamp).toLocaleString());
  const usageData = data.map((d) => d.usage);

  const config = {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'Energy Usage (kWh)',
          data: usageData,
          borderColor: '#42b983',
          backgroundColor: 'rgba(66, 185, 131, 0.2)',
          tension: 0.4,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: {
          beginAtZero: true,
          title: {
            display: true,
            text: 'kWh',
          },
        },
      },
      plugins: {
        legend: { position: 'top' },
        tooltip: { mode: 'index', intersect: false },
      },
    },
  };

  if (chartInstance.value) {
    chartInstance.value.destroy();
  }
  chartInstance.value = new Chart(chartCanvas.value, config);
};

onMounted(async () => {
  const data = await fetchData();
  renderChart(data);

  // Polling every minute for real‑time updates
  setInterval(async () => {
    const newData = await fetchData();
    renderChart(newData);
  }, 60000);
});
</script>

<style scoped>
.chart-container {
  position: relative;
  height: 400px;
}
</style>
