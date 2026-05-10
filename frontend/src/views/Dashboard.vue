<template>
  <div>
    <h1>Dashboard</h1>
    <EnergyChart />
  </div>
</template>

<script>
import EnergyChart from '../components/EnergyChart.vue'
export default {
  name: 'Dashboard',
  components: { EnergyChart }
}
</script>
