<template>
  <div class="chart-wrapper">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps({
  pingData: {
    type: Array,
    required: true
  },
  jitterData: {
    type: Array,
    required: true
  }
})

const chartCanvas = ref(null)
let latencyChart = null

// 创建图表
const createChart = () => {
  if (!chartCanvas.value) return
  
  const ctx = chartCanvas.value.getContext('2d')
  
  // 准备数据
  const labels = props.pingData.map(item => {
    const date = new Date(item.time)
    return `${date.getHours()}:${date.getMinutes().toString().padStart(2, '0')}`
  })
  
  const pingValues = props.pingData.map(item => item.value)
  const jitterValues = props.jitterData.map(item => item.value)
  
  // 创建图表
  latencyChart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: '延迟 (ms)',
          data: pingValues,
          borderColor: '#e74c3c',
          backgroundColor: 'rgba(231, 76, 60, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4,
          yAxisID: 'y'
        },
        {
          label: '抖动 (ms)',
          data: jitterValues,
          borderColor: '#9b59b6',
          backgroundColor: 'rgba(155, 89, 182, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4,
          yAxisID: 'y1'
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        title: {
          display: true,
          text: '网络延迟和抖动',
          font: {
            size: 16
          }
        },
        tooltip: {
          mode: 'index',
          intersect: false
        },
        legend: {
          position: 'top'
        }
      },
      scales: {
        x: {
          title: {
            display: true,
            text: '时间'
          }
        },
        y: {
          type: 'linear',
          display: true,
          position: 'left',
          title: {
            display: true,
            text: '延迟 (ms)'
          },
          beginAtZero: true
        },
        y1: {
          type: 'linear',
          display: true,
          position: 'right',
          title: {
            display: true,
            text: '抖动 (ms)'
          },
          beginAtZero: true,
          grid: {
            drawOnChartArea: false
          }
        }
      }
    }
  })
}

// 更新图表
const updateChart = () => {
  if (!latencyChart) return
  
  // 准备数据
  const labels = props.pingData.map(item => {
    const date = new Date(item.time)
    return `${date.getHours()}:${date.getMinutes().toString().padStart(2, '0')}`
  })
  
  const pingValues = props.pingData.map(item => item.value)
  const jitterValues = props.jitterData.map(item => item.value)
  
  // 更新图表数据
  latencyChart.data.labels = labels
  latencyChart.data.datasets[0].data = pingValues
  latencyChart.data.datasets[1].data = jitterValues
  
  // 更新图表
  latencyChart.update()
}

// 监听数据变化
watch(() => props.pingData, updateChart, { deep: true })
watch(() => props.jitterData, updateChart, { deep: true })

// 组件挂载时创建图表
onMounted(() => {
  createChart()
})
</script>

<style scoped>
.chart-wrapper {
  width: 100%;
  height: 100%;
}
</style>