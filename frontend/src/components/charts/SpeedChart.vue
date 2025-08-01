<template>
  <div class="chart-wrapper">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps({
  downloadData: {
    type: Array,
    required: true
  },
  uploadData: {
    type: Array,
    required: true
  }
})

const chartCanvas = ref(null)
let speedChart = null

// 创建图表
const createChart = () => {
  if (!chartCanvas.value) return
  
  const ctx = chartCanvas.value.getContext('2d')
  
  // 准备数据
  const labels = props.downloadData.map(item => {
    const date = new Date(item.time)
    return `${date.getHours()}:${date.getMinutes().toString().padStart(2, '0')}`
  })
  
  const downloadValues = props.downloadData.map(item => item.value)
  const uploadValues = props.uploadData.map(item => item.value)
  
  // 创建图表
  speedChart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: '下载速度 (Mbps)',
          data: downloadValues,
          borderColor: '#3498db',
          backgroundColor: 'rgba(52, 152, 219, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4
        },
        {
          label: '上传速度 (Mbps)',
          data: uploadValues,
          borderColor: '#2ecc71',
          backgroundColor: 'rgba(46, 204, 113, 0.1)',
          borderWidth: 2,
          fill: true,
          tension: 0.4
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        title: {
          display: true,
          text: '网络速度测试结果',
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
          title: {
            display: true,
            text: '速度 (Mbps)'
          },
          beginAtZero: true
        }
      }
    }
  })
}

// 更新图表
const updateChart = () => {
  if (!speedChart) return
  
  // 准备数据
  const labels = props.downloadData.map(item => {
    const date = new Date(item.time)
    return `${date.getHours()}:${date.getMinutes().toString().padStart(2, '0')}`
  })
  
  const downloadValues = props.downloadData.map(item => item.value)
  const uploadValues = props.uploadData.map(item => item.value)
  
  // 更新图表数据
  speedChart.data.labels = labels
  speedChart.data.datasets[0].data = downloadValues
  speedChart.data.datasets[1].data = uploadValues
  
  // 更新图表
  speedChart.update()
}

// 监听数据变化
watch(() => props.downloadData, updateChart, { deep: true })
watch(() => props.uploadData, updateChart, { deep: true })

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