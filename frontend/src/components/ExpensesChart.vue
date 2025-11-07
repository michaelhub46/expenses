<template>
  <v-container fluid>
    <v-card>
      <v-card-title>
        <h2>Expenses by Month</h2>
      </v-card-title>
      <v-card-text>
        <Bar :data="chartData" :options="chartOptions" />
      </v-card-text>
    </v-card>
  </v-container>
</template>

<script setup>
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const props = defineProps({
  expenses: {
    type: Array,
    default: () => []
  }
})

const chartData = computed(() => ({
  labels: props.expenses.map(e => e.month),
  datasets: [{
    label: 'Total Expenses (EUR)',
    data: props.expenses.map(e => e.total_amount),
    backgroundColor: 'rgba(33, 150, 243, 0.7)',
    borderColor: 'rgba(33, 150, 243, 1)',
    borderWidth: 1
  }]
}))

const chartOptions = {
  responsive: true,
  maintainAspectRatio: true,
  plugins: {
    legend: {
      display: true,
      position: 'top'
    },
    title: {
      display: false
    }
  },
  scales: {
    y: {
      beginAtZero: true,
      ticks: {
        callback: (value) => `€${value.toLocaleString()}`
      }
    }
  }
}
</script>
