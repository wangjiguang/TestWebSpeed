<template>
  <div class="results-container">
    <div class="results-header">
      <h2>测试结果详情</h2>
      <p class="timestamp">测试时间: {{ formattedTimestamp }}</p>
    </div>
    
    <div class="results-content">
      <div class="metrics-cards">
        <div class="metric-card" v-for="(metric, index) in metrics" :key="index">
          <div class="metric-header">
            <h3>{{ metric.name }}</h3>
            <div class="rating" :class="metric.rating">{{ metric.ratingText }}</div>
          </div>
          <div class="metric-value">{{ metric.value }} <span class="unit">{{ metric.unit }}</span></div>
          <p class="metric-description">{{ metric.description }}</p>
        </div>
      </div>
      
      <div class="charts-section">
        <h3>性能图表</h3>
        <div class="chart-container">
          <SpeedChart :downloadData="downloadData" :uploadData="uploadData" />
        </div>
        
        <div class="chart-container">
          <LatencyChart :pingData="pingData" :jitterData="jitterData" />
        </div>
      </div>
      
      <div class="comparison-section">
        <h3>与平均水平比较</h3>
        <div class="comparison-chart">
          <ComparisonChart :userResults="userResults" :averageResults="averageResults" />
        </div>
      </div>
      
      <div class="recommendations">
        <h3>网络优化建议</h3>
        <div class="recommendation-list">
          <div class="recommendation-item" v-for="(rec, index) in recommendations" :key="index">
            <div class="recommendation-icon" :class="rec.icon"></div>
            <div class="recommendation-content">
              <h4>{{ rec.title }}</h4>
              <p>{{ rec.description }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <div class="action-buttons">
      <el-button type="primary" @click="saveResults">保存结果</el-button>
      <el-button @click="shareResults">分享结果</el-button>
      <el-button @click="goBack">返回</el-button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useSpeedTestStore } from '../stores/speedtest'
// 这里假设我们已经创建了这些图表组件
// 实际项目中需要实现这些组件
import SpeedChart from '../components/charts/SpeedChart.vue'
import LatencyChart from '../components/charts/LatencyChart.vue'
import ComparisonChart from '../components/charts/ComparisonChart.vue'

const router = useRouter()
const speedTestStore = useSpeedTestStore()

// 获取测试结果
const testResults = computed(() => speedTestStore.getLatestResults)

// 格式化时间戳
const formattedTimestamp = computed(() => {
  if (!testResults.value.timestamp) return '未知'
  const date = new Date(testResults.value.timestamp)
  return date.toLocaleString('zh-CN')
})

// 测试指标
const metrics = computed(() => [
  {
    name: '下载速度',
    value: testResults.value.download || 0,
    unit: 'Mbps',
    rating: getRating(testResults.value.download, 'download'),
    ratingText: getRatingText(getRating(testResults.value.download, 'download')),
    description: '下载速度表示您的网络从互联网下载数据的速率。较高的下载速度意味着更快的网页加载、视频流畅播放和文件下载。'
  },
  {
    name: '上传速度',
    value: testResults.value.upload || 0,
    unit: 'Mbps',
    rating: getRating(testResults.value.upload, 'upload'),
    ratingText: getRatingText(getRating(testResults.value.upload, 'upload')),
    description: '上传速度表示您的网络向互联网发送数据的速率。较高的上传速度对于视频会议、在线游戏和文件上传非常重要。'
  },
  {
    name: '延迟',
    value: testResults.value.ping || 0,
    unit: 'ms',
    rating: getRating(testResults.value.ping, 'ping'),
    ratingText: getRatingText(getRating(testResults.value.ping, 'ping')),
    description: '延迟表示数据从您的设备到服务器再返回所需的时间。较低的延迟对于在线游戏、视频通话和实时应用至关重要。'
  },
  {
    name: '抖动',
    value: testResults.value.jitter || 0,
    unit: 'ms',
    rating: getRating(testResults.value.jitter, 'jitter'),
    ratingText: getRatingText(getRating(testResults.value.jitter, 'jitter')),
    description: '抖动表示延迟的变化程度。较低的抖动意味着更稳定的连接，对于视频通话和在线游戏尤为重要。'
  },
  {
    name: '丢包率',
    value: testResults.value.packetLoss || 0,
    unit: '%',
    rating: getRating(testResults.value.packetLoss, 'packetLoss'),
    ratingText: getRatingText(getRating(testResults.value.packetLoss, 'packetLoss')),
    description: '丢包率表示传输过程中丢失的数据包百分比。较低的丢包率意味着更可靠的连接，对于所有网络活动都很重要。'
  }
])

// 获取评级
const getRating = (value, type) => {
  if (value === undefined || value === null) return 'unknown'
  
  switch (type) {
    case 'download':
      return value > 100 ? 'excellent' : value > 50 ? 'good' : value > 20 ? 'average' : 'poor'
    case 'upload':
      return value > 50 ? 'excellent' : value > 20 ? 'good' : value > 10 ? 'average' : 'poor'
    case 'ping':
      return value < 20 ? 'excellent' : value < 50 ? 'good' : value < 100 ? 'average' : 'poor'
    case 'jitter':
      return value < 3 ? 'excellent' : value < 10 ? 'good' : value < 20 ? 'average' : 'poor'
    case 'packetLoss':
      return value < 0.5 ? 'excellent' : value < 1 ? 'good' : value < 2 ? 'average' : 'poor'
    default:
      return 'unknown'
  }
}

// 获取评级文本
const getRatingText = (rating) => {
  const ratingMap = {
    'excellent': '极佳',
    'good': '良好',
    'average': '一般',
    'poor': '较差',
    'unknown': '未知'
  }
  return ratingMap[rating] || '未知'
}

// 模拟图表数据
const downloadData = ref([])
const uploadData = ref([])
const pingData = ref([])
const jitterData = ref([])

// 模拟比较数据
const userResults = ref({
  download: testResults.value.download || 0,
  upload: testResults.value.upload || 0,
  ping: testResults.value.ping || 0,
  jitter: testResults.value.jitter || 0,
  packetLoss: testResults.value.packetLoss || 0
})

const averageResults = ref({
  download: 85,
  upload: 30,
  ping: 35,
  jitter: 5,
  packetLoss: 0.8
})

// 网络优化建议
const recommendations = ref([
  {
    title: '更换DNS服务器',
    description: '使用更快的DNS服务器（如Google DNS 8.8.8.8或CloudFlare 1.1.1.1）可能会提高您的网页加载速度。',
    icon: 'dns-icon'
  },
  {
    title: '优化Wi-Fi设置',
    description: '将路由器放置在中心位置，远离干扰源，并考虑使用5GHz频段以获得更好的性能。',
    icon: 'wifi-icon'
  },
  {
    title: '检查网络拥塞',
    description: '在网络使用高峰期，您的网络可能会变慢。尝试在非高峰时段进行大型下载或上传。',
    icon: 'traffic-icon'
  },
  {
    title: '联系您的网络服务提供商',
    description: '如果您的网速持续低于您支付的套餐速度，请联系您的网络服务提供商。',
    icon: 'support-icon'
  }
])

// 生成模拟图表数据
onMounted(() => {
  // 生成下载速度数据
  const downloadValue = testResults.value.download || 50
  downloadData.value = generateTimeSeriesData(10, downloadValue, downloadValue * 0.2)
  
  // 生成上传速度数据
  const uploadValue = testResults.value.upload || 20
  uploadData.value = generateTimeSeriesData(10, uploadValue, uploadValue * 0.2)
  
  // 生成延迟数据
  const pingValue = testResults.value.ping || 30
  pingData.value = generateTimeSeriesData(20, pingValue, 10)
  
  // 生成抖动数据
  const jitterValue = testResults.value.jitter || 5
  jitterData.value = generateTimeSeriesData(20, jitterValue, 3)
})

// 生成时间序列数据
const generateTimeSeriesData = (points, baseValue, variance) => {
  const data = []
  for (let i = 0; i < points; i++) {
    const time = new Date(Date.now() - (points - i) * 1000)
    const value = baseValue + (Math.random() * 2 - 1) * variance
    data.push({
      time: time.toISOString(),
      value: Math.max(0, value.toFixed(2))
    })
  }
  return data
}

// 保存结果
const saveResults = () => {
  // 在实际应用中，这里会调用API保存结果到服务器
  // 或者导出为PDF/图片等
  console.log('保存结果')
}

// 分享结果
const shareResults = () => {
  // 在实际应用中，这里会实现分享功能
  console.log('分享结果')
}

// 返回主页
const goBack = () => {
  router.push('/')
}
</script>

<style scoped>
.results-container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 1rem;
}

.results-header {
  margin-bottom: 2rem;
  text-align: center;
}

.timestamp {
  color: #666;
  font-style: italic;
}

.metrics-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 3rem;
}

.metric-card {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
}

.metric-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.rating {
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
}

.excellent {
  background-color: #d4edda;
  color: #155724;
}

.good {
  background-color: #d1ecf1;
  color: #0c5460;
}

.average {
  background-color: #fff3cd;
  color: #856404;
}

.poor {
  background-color: #f8d7da;
  color: #721c24;
}

.metric-value {
  font-size: 2.5rem;
  font-weight: bold;
  margin: 1rem 0;
}

.unit {
  font-size: 1rem;
  color: #888;
}

.metric-description {
  color: #666;
  font-size: 0.9rem;
}

.charts-section, .comparison-section, .recommendations {
  margin: 3rem 0;
}

.chart-container {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  margin: 1.5rem 0;
  height: 300px;
}

.recommendation-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}

.recommendation-item {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  display: flex;
  align-items: flex-start;
}

.recommendation-icon {
  font-size: 1.5rem;
  margin-right: 1rem;
  color: var(--primary-color);
}

.recommendation-content h4 {
  margin-bottom: 0.5rem;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 1rem;
  margin-top: 3rem;
}

/* 图标样式 */
.dns-icon::before { content: "🔄"; }
.wifi-icon::before { content: "📶"; }
.traffic-icon::before { content: "🚦"; }
.support-icon::before { content: "📞"; }

@media (max-width: 768px) {
  .metrics-cards, .recommendation-list {
    grid-template-columns: 1fr;
  }
  
  .chart-container {
    height: 250px;
  }
}
