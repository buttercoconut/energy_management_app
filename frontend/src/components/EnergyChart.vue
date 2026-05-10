<template>
  <div>
    <canvas id="energyChart"></canvas>
  </div>
</template>

<script>
import { onMounted, ref } from 'vue'
import Chart from 'chart.js/auto'

export default {
  name: 'EnergyChart',
  setup() {
    const chartRef = ref(null)
    onMounted(() => {
      const ctx = document.getElementById('energyChart').getContext('2d')
      new Chart(ctx, {
        type: 'line',
        data: {
          labels: ['10:00', '10:05', '10:10', '10:15', '10:20'],
          datasets: [
            {
              label: 'Device 1 Usage (kWh)',
              data: [5, 4.8, 5.2, 5.0, 4.9],
              borderColor: 'rgb(75, 192, 192)',
              tension: 0.1
            }
          ]
        },
        options: {
          responsive: true,
          scales: {
            y: {
              beginAtZero: true
            }
          }
        }
      })
    })
  }
}
</script>
