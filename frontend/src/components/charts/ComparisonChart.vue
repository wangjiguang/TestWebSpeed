<template>
  <div class="chart-wrapper">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps({
  userResults: {
    type: Object,
    required: true
  },
  averageResults: {
    type: Object,
    required: true
  }
})

const chartCanvas = ref(null)
let comparisonChart = null

// 创建图表
const createChart = () => {
  if (!chartCanvas.value) return
  
  const ctx = chartCanvas.value.getContext('2d')
  
  // 准备数据
  const labels = ['下载速度 (Mbps)', '上传速度 (Mbps)', '延迟 (ms)', '抖动 (ms)', '丢包率 (%)']
  
  const userValues = [
    props.userResults.download,
    props.userResults.upload,
    props.userResults.ping,
    props.userResults.jitter,
    props.userResults.packetLoss
  ]
  
  const averageValues = [
    props.averageResults.download,
    props.averageResults.upload,
    props.averageResults.ping,
    props.averageResults.jitter,
    props.averageResults.packetLoss
  ]
  
  // 创建图表
  comparisonChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels,
      datasets: [
        {
          label: '您的结果',
          data: userValues,
          backgroundColor: 'rgba(52, 152, 219, 0.7)',
          borderColor: 'rgba(52, 152, 219, 1)',
          borderWidth: 1
        },
        {
          label: '平均水平',
          data: averageValues,
          backgroundColor: 'rgba(149, 165, 166, 0.7)',
          borderColor: 'rgba(149, 165, 166, 1)',
          borderWidth: 1
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        title: {
          display: true,
          text: '与平均水平比较',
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
            text: '测试指标'
          }
        },
        y: {
          title: {
            display: true,
            text: '数值'
          },
          beginAtZero: true
        }
      }
    }
  })
}

// 更新图表
const updateChart = () => {
  if (!comparisonChart) return
  
  // 准备数据
  const userValues = [
    props.userResults.download,
    props.userResults.upload,
    props.userResults.ping,
    props.userResults.jitter,
    props.userResults.packetLoss
  ]
  
  const averageValues = [
    props.averageResults.download,
    props.averageResults.upload,
    props.averageResults.ping,
    props.averageResults.jitter,
    props.averageResults.packetLoss
  ]
  
  // 更新图表数据
  comparisonChart.data.datasets[0].data = userValues
  comparisonChart.data.datasets[1].data = averageValues
  
  // 更新图表
  comparisonChart.update()
}

// 监听数据变化
watch(() => props.userResults, updateChart, { deep: true })
watch(() => props.averageResults, updateChart, { deep: true })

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