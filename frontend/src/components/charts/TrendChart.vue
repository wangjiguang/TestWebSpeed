<template>
  <div class="chart-wrapper">
    <canvas ref="chartCanvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'

const props = defineProps({
  historyData: {
    type: Array,
    required: true
  },
  selectedMetric: {
    type: String,
    required: true
  }
})

const chartCanvas = ref(null)
let trendChart = null

// 获取指标名称
const getMetricName = (metric) => {
  const metricNames = {
    'download': '下载速度 (Mbps)',
    'upload': '上传速度 (Mbps)',
    'ping': '延迟 (ms)',
    'jitter': '抖动 (ms)',
    'packetLoss': '丢包率 (%)'
  }
  return metricNames[metric] || metric
}

// 获取指标颜色
const getMetricColor = (metric) => {
  const metricColors = {
    'download': '#3498db',
    'upload': '#2ecc71',
    'ping': '#e74c3c',
    'jitter': '#9b59b6',
    'packetLoss': '#f39c12'
  }
  return metricColors[metric] || '#3498db'
}

// 创建图表
const createChart = () => {
  if (!chartCanvas.value || props.historyData.length === 0) return
  
  const ctx = chartCanvas.value.getContext('2d')
  
  // 准备数据
  const sortedData = [...props.historyData].sort((a, b) => new Date(a.timestamp) - new Date(b.timestamp))
  
  const labels = sortedData.map(item => {
    const date = new Date(item.timestamp)
    return date.toLocaleDateString('zh-CN')
  })
  
  const values = sortedData.map(item => item[props.selectedMetric])
  const metricColor = getMetricColor(props.selectedMetric)
  
  // 创建图表
  trendChart = new Chart(ctx, {
    type: 'line',
    data: {
      labels: labels,
      datasets: [
        {
          label: getMetricName(props.selectedMetric),
          data: values,
          borderColor: metricColor,
          backgroundColor: `${metricColor}33`,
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
          text: `${getMetricName(props.selectedMetric)}趋势`,
          font: {
            size: 16
          }
        },
        tooltip: {
          mode: 'index',
          intersect: false
        },
        legend: {
          display: false
        }
      },
      scales: {
        x: {
          title: {
            display: true,
            text: '日期'
          }
        },
        y: {
          title: {
            display: true,
            text: getMetricName(props.selectedMetric)
          },
          beginAtZero: true
        }
      }
    }
  })
}

// 更新图表
const updateChart = () => {
  if (!trendChart || props.historyData.length === 0) return
  
  // 准备数据
  const sortedData = [...props.historyData].sort((a, b) => new Date(a.timestamp) - new Date(b.timestamp))
  
  const labels = sortedData.map(item => {
    const date = new Date(item.timestamp)
    return date.toLocaleDateString('zh-CN')
  })
  
  const values = sortedData.map(item => item[props.selectedMetric])
  const metricColor = getMetricColor(props.selectedMetric)
  
  // 更新图表数据
  trendChart.data.labels = labels
  trendChart.data.datasets[0].data = values
  trendChart.data.datasets[0].label = getMetricName(props.selectedMetric)
  trendChart.data.datasets[0].borderColor = metricColor
  trendChart.data.datasets[0].backgroundColor = `${metricColor}33`
  
  // 更新标题
  trendChart.options.plugins.title.text = `${getMetricName(props.selectedMetric)}趋势`
  trendChart.options.scales.y.title.text = getMetricName(props.selectedMetric)
  
  // 更新图表
  trendChart.update()
}

// 监听数据变化
watch(() => props.historyData, updateChart, { deep: true })
watch(() => props.selectedMetric, updateChart)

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