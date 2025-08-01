<template>
  <div class="home-container">
    <div class="test-card">
      <h2>网络速度测试</h2>
      <p class="description">测量您的网络下载速度、上传速度、延迟、抖动和丢包率</p>
      
      <div v-if="!testStarted && !testCompleted" class="start-section">
        <el-button type="primary" size="large" @click="startTest" :loading="loading">
          开始测试
        </el-button>
        <p class="tip">点击按钮开始全面的网络性能测试</p>
      </div>
      
      <div v-if="testStarted && !testCompleted" class="progress-section">
        <div class="test-stage">
          <h3>{{ currentStage.title }}</h3>
          <p>{{ currentStage.description }}</p>
          <el-progress 
            :percentage="currentStage.progress" 
            :status="currentStage.status"
            :stroke-width="10"
            :show-text="false"
          />
          <p class="progress-text">{{ currentStage.progress }}%</p>
        </div>
        
        <div class="metrics-preview">
          <div v-for="(metric, index) in currentMetrics" :key="index" class="metric-item">
            <div class="metric-name">{{ metric.name }}</div>
            <div class="metric-value">{{ metric.value }}</div>
            <div class="metric-unit">{{ metric.unit }}</div>
          </div>
        </div>
      </div>
      
      <div v-if="testCompleted" class="results-summary">
        <h3>测试完成！</h3>
        <div class="metrics-grid">
          <div class="metric-box" v-for="(result, index) in testResults" :key="index">
            <div class="metric-icon" :class="result.icon"></div>
            <div class="metric-title">{{ result.name }}</div>
            <div class="metric-result">{{ result.value }} <span class="unit">{{ result.unit }}</span></div>
            <div class="metric-rating" :class="result.rating">{{ result.ratingText }}</div>
          </div>
        </div>
        
        <div class="action-buttons">
          <el-button type="primary" @click="viewDetailedResults">查看详细结果</el-button>
          <el-button @click="restartTest">重新测试</el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useSpeedTestStore } from '../stores/speedtest'
import axios from 'axios'

const router = useRouter()
const speedTestStore = useSpeedTestStore()

// 状态变量
const loading = ref(false)
const testStarted = ref(false)
const testCompleted = ref(false)
const testStages = reactive([
  { id: 'ping', title: '测量网络延迟', description: '正在测量您的网络延迟和抖动...', progress: 0, status: 'active' },
  { id: 'download', title: '测量下载速度', description: '正在测量您的下载速度...', progress: 0, status: 'wait' },
  { id: 'upload', title: '测量上传速度', description: '正在测量您的上传速度...', progress: 0, status: 'wait' },
  { id: 'packetLoss', title: '测量丢包率', description: '正在测量您的网络丢包率...', progress: 0, status: 'wait' }
])
const currentStageIndex = ref(0)
const currentStage = computed(() => testStages[currentStageIndex.value])

// 临时测试数据
const currentMetrics = reactive([
  { name: '延迟', value: '-- ', unit: 'ms' },
  { name: '下载速度', value: '-- ', unit: 'Mbps' },
  { name: '上传速度', value: '-- ', unit: 'Mbps' },
  { name: '抖动', value: '-- ', unit: 'ms' },
  { name: '丢包率', value: '-- ', unit: '%' }
])

// 最终测试结果
const testResults = reactive([
  { name: '下载速度', value: 0, unit: 'Mbps', icon: 'download-icon', rating: '', ratingText: '' },
  { name: '上传速度', value: 0, unit: 'Mbps', icon: 'upload-icon', rating: '', ratingText: '' },
  { name: '延迟', value: 0, unit: 'ms', icon: 'ping-icon', rating: '', ratingText: '' },
  { name: '抖动', value: 0, unit: 'ms', icon: 'jitter-icon', rating: '', ratingText: '' },
  { name: '丢包率', value: 0, unit: '%', icon: 'packet-loss-icon', rating: '', ratingText: '' }
])

// 开始测试
const startTest = async () => {
  loading.value = true
  testStarted.value = true
  
  try {
    // 在实际应用中，这里会调用后端API
    await runTestSequence()
    
    // 存储测试结果
    speedTestStore.setTestResults({
      timestamp: new Date().toISOString(),
      download: testResults[0].value,
      upload: testResults[1].value,
      ping: testResults[2].value,
      jitter: testResults[3].value,
      packetLoss: testResults[4].value
    })
    
    testCompleted.value = true
  } catch (error) {
    console.error('测试过程中出错:', error)
    // 显示错误提示
  } finally {
    loading.value = false
  }
}

// 模拟测试过程
const runTestSequence = async () => {
  // 模拟延迟测试
  await runTestStage(0, async (progress) => {
    if (progress === 100) {
      const pingValue = Math.floor(Math.random() * 50) + 10
      const jitterValue = Math.floor(Math.random() * 10) + 1
      
      currentMetrics[0].value = pingValue
      currentMetrics[3].value = jitterValue
      
      testResults[2].value = pingValue
      testResults[3].value = jitterValue
      
      // 设置评级
      setRating(testResults[2], pingValue < 20 ? 'excellent' : pingValue < 50 ? 'good' : pingValue < 100 ? 'average' : 'poor')
      setRating(testResults[3], jitterValue < 3 ? 'excellent' : jitterValue < 10 ? 'good' : jitterValue < 20 ? 'average' : 'poor')
    }
  })
  
  // 模拟下载测试
  await runTestStage(1, async (progress) => {
    if (progress % 20 === 0) {
      const downloadSpeed = Math.floor(Math.random() * 50) + 20
      currentMetrics[1].value = downloadSpeed
      
      if (progress === 100) {
        testResults[0].value = downloadSpeed
        setRating(testResults[0], downloadSpeed > 100 ? 'excellent' : downloadSpeed > 50 ? 'good' : downloadSpeed > 20 ? 'average' : 'poor')
      }
    }
  })
  
  // 模拟上传测试
  await runTestStage(2, async (progress) => {
    if (progress % 20 === 0) {
      const uploadSpeed = Math.floor(Math.random() * 20) + 5
      currentMetrics[2].value = uploadSpeed
      
      if (progress === 100) {
        testResults[1].value = uploadSpeed
        setRating(testResults[1], uploadSpeed > 50 ? 'excellent' : uploadSpeed > 20 ? 'good' : uploadSpeed > 10 ? 'average' : 'poor')
      }
    }
  })
  
  // 模拟丢包测试
  await runTestStage(3, async (progress) => {
    if (progress === 100) {
      const packetLoss = (Math.random() * 2).toFixed(1)
      currentMetrics[4].value = packetLoss
      testResults[4].value = packetLoss
      setRating(testResults[4], packetLoss < 0.5 ? 'excellent' : packetLoss < 1 ? 'good' : packetLoss < 2 ? 'average' : 'poor')
    }
  })
}

// 模拟单个测试阶段
const runTestStage = async (stageIndex, callback) => {
  currentStageIndex.value = stageIndex
  testStages[stageIndex].status = 'active'
  
  for (let i = 0; i <= 100; i += 5) {
    testStages[stageIndex].progress = i
    await callback(i)
    await new Promise(resolve => setTimeout(resolve, 100))
  }
  
  testStages[stageIndex].status = 'success'
  if (stageIndex < testStages.length - 1) {
    testStages[stageIndex + 1].status = 'active'
  }
}

// 设置评级
const setRating = (result, rating) => {
  result.rating = rating
  result.ratingText = {
    'excellent': '极佳',
    'good': '良好',
    'average': '一般',
    'poor': '较差'
  }[rating]
}

// 查看详细结果
const viewDetailedResults = () => {
  router.push('/results')
}

// 重新测试
const restartTest = () => {
  // 重置所有状态
  testStarted.value = false
  testCompleted.value = false
  currentStageIndex.value = 0
  
  testStages.forEach(stage => {
    stage.progress = 0
    stage.status = 'wait'
  })
  testStages[0].status = 'active'
  
  currentMetrics.forEach(metric => {
    metric.value = '-- '
  })
}
</script>

<style scoped>
.home-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 70vh;
}

.test-card {
  background: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  padding: 2rem;
  width: 100%;
  max-width: 800px;
  text-align: center;
}

.description {
  color: #666;
  margin-bottom: 2rem;
}

.start-section {
  margin: 3rem 0;
}

.tip {
  margin-top: 1rem;
  font-size: 0.9rem;
  color: #888;
}

.progress-section {
  margin: 2rem 0;
}

.test-stage {
  margin-bottom: 2rem;
}

.progress-text {
  margin-top: 0.5rem;
  font-weight: bold;
}

.metrics-preview {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 1.5rem;
  margin-top: 2rem;
}

.metric-item {
  background: #f8f9fa;
  border-radius: 6px;
  padding: 1rem;
  min-width: 120px;
}

.metric-name {
  font-size: 0.9rem;
  color: #666;
}

.metric-value {
  font-size: 1.5rem;
  font-weight: bold;
  margin: 0.5rem 0;
}

.metric-unit {
  font-size: 0.8rem;
  color: #888;
}

.results-summary {
  margin: 2rem 0;
}

.metrics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin: 2rem 0;
}

.metric-box {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
  transition: transform 0.2s;
}

.metric-box:hover {
  transform: translateY(-5px);
}

.metric-icon {
  font-size: 2rem;
  margin-bottom: 1rem;
}

.metric-title {
  font-size: 1rem;
  color: #666;
}

.metric-result {
  font-size: 2rem;
  font-weight: bold;
  margin: 0.5rem 0;
}

.unit {
  font-size: 1rem;
  color: #888;
}

.metric-rating {
  display: inline-block;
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

.action-buttons {
  margin-top: 2rem;
  display: flex;
  justify-content: center;
  gap: 1rem;
}

/* 图标样式 */
.download-icon::before { content: "↓"; }
.upload-icon::before { content: "↑"; }
.ping-icon::before { content: "⟳"; }
.jitter-icon::before { content: "⇅"; }
.packet-loss-icon::before { content: "⊗"; }

@media (max-width: 768px) {
  .test-card {
    padding: 1.5rem;
  }
  
  .metrics-grid {
    grid-template-columns: 1fr;
  }
}
</style>