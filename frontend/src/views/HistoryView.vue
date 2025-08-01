<template>
  <div class="history-container">
    <h2>测试历史记录</h2>
    <p class="description">查看您过去的网络测试结果，了解网络性能的变化趋势</p>
    
    <div v-if="testHistory.length === 0" class="empty-state">
      <div class="empty-icon">📊</div>
      <h3>暂无测试记录</h3>
      <p>完成您的第一次网速测试后，结果将显示在这里</p>
      <el-button type="primary" @click="goToTest">开始测试</el-button>
    </div>
    
    <div v-else class="history-content">
      <div class="filters">
        <el-select v-model="timeFilter" placeholder="时间范围">
          <el-option label="全部时间" value="all" />
          <el-option label="最近7天" value="week" />
          <el-option label="最近30天" value="month" />
        </el-select>
        
        <el-select v-model="metricFilter" placeholder="排序指标">
          <el-option label="测试时间" value="timestamp" />
          <el-option label="下载速度" value="download" />
          <el-option label="上传速度" value="upload" />
          <el-option label="延迟" value="ping" />
        </el-select>
      </div>
      
      <div class="trend-chart">
        <h3>性能趋势</h3>
        <div class="chart-container">
          <TrendChart :historyData="filteredHistory" :selectedMetric="chartMetric" />
        </div>
        
        <div class="metric-toggles">
          <el-radio-group v-model="chartMetric" size="small">
            <el-radio-button label="download">下载速度</el-radio-button>
            <el-radio-button label="upload">上传速度</el-radio-button>
            <el-radio-button label="ping">延迟</el-radio-button>
            <el-radio-button label="jitter">抖动</el-radio-button>
          </el-radio-group>
        </div>
      </div>
      
      <div class="history-table">
        <h3>测试记录</h3>
        <el-table :data="filteredHistory" style="width: 100%" stripe>
          <el-table-column prop="formattedDate" label="测试时间" width="180" />
          <el-table-column prop="download" label="下载速度" width="120">
            <template #default="scope">
              {{ scope.row.download }} Mbps
            </template>
          </el-table-column>
          <el-table-column prop="upload" label="上传速度" width="120">
            <template #default="scope">
              {{ scope.row.upload }} Mbps
            </template>
          </el-table-column>
          <el-table-column prop="ping" label="延迟" width="100">
            <template #default="scope">
              {{ scope.row.ping }} ms
            </template>
          </el-table-column>
          <el-table-column prop="jitter" label="抖动" width="100">
            <template #default="scope">
              {{ scope.row.jitter }} ms
            </template>
          </el-table-column>
          <el-table-column prop="packetLoss" label="丢包率" width="100">
            <template #default="scope">
              {{ scope.row.packetLoss }} %
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" @click="viewDetails(scope.row)">查看详情</el-button>
              <el-button size="small" type="danger" @click="deleteRecord(scope.row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
      
      <div class="statistics">
        <h3>统计摘要</h3>
        <div class="stats-cards">
          <div class="stat-card">
            <div class="stat-title">平均下载速度</div>
            <div class="stat-value">{{ averageStats.download }} <span class="unit">Mbps</span></div>
          </div>
          <div class="stat-card">
            <div class="stat-title">平均上传速度</div>
            <div class="stat-value">{{ averageStats.upload }} <span class="unit">Mbps</span></div>
          </div>
          <div class="stat-card">
            <div class="stat-title">平均延迟</div>
            <div class="stat-value">{{ averageStats.ping }} <span class="unit">ms</span></div>
          </div>
          <div class="stat-card">
            <div class="stat-title">测试次数</div>
            <div class="stat-value">{{ filteredHistory.length }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useSpeedTestStore } from '../stores/speedtest'
// 假设我们已经创建了这个图表组件
import TrendChart from '../components/charts/TrendChart.vue'

const router = useRouter()
const speedTestStore = useSpeedTestStore()

// 过滤器
const timeFilter = ref('all')
const metricFilter = ref('timestamp')
const chartMetric = ref('download')

// 模拟测试历史数据
const testHistory = ref([
  {
    id: 1,
    timestamp: '2024-05-01T10:30:00Z',
    download: 85.5,
    upload: 25.3,
    ping: 18,
    jitter: 3.2,
    packetLoss: 0.2
  },
  {
    id: 2,
    timestamp: '2024-05-03T15:45:00Z',
    download: 92.1,
    upload: 28.7,
    ping: 15,
    jitter: 2.8,
    packetLoss: 0.1
  },
  {
    id: 3,
    timestamp: '2024-05-05T20:15:00Z',
    download: 78.3,
    upload: 22.9,
    ping: 22,
    jitter: 4.5,
    packetLoss: 0.5
  },
  {
    id: 4,
    timestamp: '2024-05-08T09:20:00Z',
    download: 65.7,
    upload: 19.8,
    ping: 35,
    jitter: 6.2,
    packetLoss: 0.8
  },
  {
    id: 5,
    timestamp: '2024-05-10T14:10:00Z',
    download: 88.2,
    upload: 26.5,
    ping: 17,
    jitter: 3.0,
    packetLoss: 0.3
  }
])

// 格式化日期
const formatDate = (timestamp) => {
  if (!timestamp) return '未知'
  const date = new Date(timestamp)
  return date.toLocaleString('zh-CN')
}

// 过滤和排序历史记录
const filteredHistory = computed(() => {
  let filtered = [...testHistory.value]
  
  // 时间过滤
  if (timeFilter.value === 'week') {
    const oneWeekAgo = new Date()
    oneWeekAgo.setDate(oneWeekAgo.getDate() - 7)
    filtered = filtered.filter(item => new Date(item.timestamp) >= oneWeekAgo)
  } else if (timeFilter.value === 'month') {
    const oneMonthAgo = new Date()
    oneMonthAgo.setMonth(oneMonthAgo.getMonth() - 1)
    filtered = filtered.filter(item => new Date(item.timestamp) >= oneMonthAgo)
  }
  
  // 添加格式化日期
  filtered = filtered.map(item => ({
    ...item,
    formattedDate: formatDate(item.timestamp)
  }))
  
  // 排序
  filtered.sort((a, b) => {
    if (metricFilter.value === 'timestamp') {
      return new Date(b.timestamp) - new Date(a.timestamp) // 最新的在前
    } else if (['download', 'upload'].includes(metricFilter.value)) {
      return b[metricFilter.value] - a[metricFilter.value] // 大的在前
    } else {
      return a[metricFilter.value] - b[metricFilter.value] // 小的在前（对于延迟等指标）
    }
  })
  
  return filtered
})

// 计算平均统计数据
const averageStats = computed(() => {
  if (filteredHistory.value.length === 0) {
    return { download: 0, upload: 0, ping: 0 }
  }
  
  const sum = filteredHistory.value.reduce((acc, item) => {
    return {
      download: acc.download + item.download,
      upload: acc.upload + item.upload,
      ping: acc.ping + item.ping
    }
  }, { download: 0, upload: 0, ping: 0 })
  
  const count = filteredHistory.value.length
  
  return {
    download: (sum.download / count).toFixed(1),
    upload: (sum.upload / count).toFixed(1),
    ping: (sum.ping / count).toFixed(0)
  }
})

// 查看详情
const viewDetails = (record) => {
  // 在实际应用中，这里会跳转到详情页面
  console.log('查看记录详情:', record)
  // 可以将选中的记录存储到store中，然后跳转到结果页面
  speedTestStore.setTestResults(record)
  router.push('/results')
}

// 删除记录
const deleteRecord = (record) => {
  // 在实际应用中，这里会调用API删除记录
  console.log('删除记录:', record)
  const index = testHistory.value.findIndex(item => item.id === record.id)
  if (index !== -1) {
    testHistory.value.splice(index, 1)
  }
}

// 跳转到测试页面
const goToTest = () => {
  router.push('/')
}
</script>

<style scoped>
.history-container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 1rem;
}

.description {
  color: #666;
  margin-bottom: 2rem;
  text-align: center;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  color: #ccc;
}

.filters {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}

.trend-chart {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  margin-bottom: 2rem;
}

.chart-container {
  height: 300px;
  margin: 1.5rem 0;
}

.metric-toggles {
  text-align: center;
  margin-top: 1rem;
}

.history-table {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  margin-bottom: 2rem;
}

.statistics {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}

.stat-card {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
}

.stat-title {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 0.5rem;
}

.stat-value {
  font-size: 2rem;
  font-weight: bold;
}

.unit {
  font-size: 1rem;
  color: #888;
}

@media (max-width: 768px) {
  .filters {
    flex-direction: column;
  }
  
  .stats-cards {
    grid-template-columns: 1fr 1fr;
  }
  
  .chart-container {
    height: 250px;
  }
}
</style>