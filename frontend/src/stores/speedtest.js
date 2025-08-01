import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useSpeedTestStore = defineStore('speedtest', () => {
  // 状态
  const testResults = ref([])
  const latestResult = ref({})
  
  // 获取器
  const getTestResults = computed(() => testResults.value)
  const getLatestResults = computed(() => latestResult.value)
  
  // 动作
  function setTestResults(results) {
    // 添加到历史记录
    testResults.value.push(results)
    // 设置为最新结果
    latestResult.value = results
    // 保存到本地存储
    saveToLocalStorage()
  }
  
  function clearTestResults() {
    testResults.value = []
    latestResult.value = {}
    // 清除本地存储
    localStorage.removeItem('speedtest_results')
  }
  
  function loadFromLocalStorage() {
    const savedResults = localStorage.getItem('speedtest_results')
    if (savedResults) {
      try {
        const parsed = JSON.parse(savedResults)
        testResults.value = parsed.testResults || []
        latestResult.value = parsed.latestResult || {}
      } catch (error) {
        console.error('加载本地存储数据失败:', error)
      }
    }
  }
  
  function saveToLocalStorage() {
    try {
      localStorage.setItem('speedtest_results', JSON.stringify({
        testResults: testResults.value,
        latestResult: latestResult.value
      }))
    } catch (error) {
      console.error('保存到本地存储失败:', error)
    }
  }
  
  // 初始化时从本地存储加载数据
  loadFromLocalStorage()
  
  return {
    testResults,
    latestResult,
    getTestResults,
    getLatestResults,
    setTestResults,
    clearTestResults
  }
})