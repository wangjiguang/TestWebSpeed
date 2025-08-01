<template>
  <div class="about-container">
    <div class="about-header">
      <h2>关于网速测试工具</h2>
      <p class="version">版本 1.0.0</p>
    </div>
    
    <div class="about-content">
      <div class="section">
        <h3>测试工具介绍</h3>
        <p>网速测试工具是一款专业的网络性能测量应用，旨在帮助用户准确评估其互联网连接质量。通过测量下载速度、上传速度、网络延迟、抖动和丢包率等关键指标，用户可以全面了解其网络性能，并根据测试结果进行相应的优化。</p>
      </div>
      
      <div class="section">
        <h3>测试方法说明</h3>
        <div class="method-cards">
          <div class="method-card">
            <div class="method-icon">↓</div>
            <h4>下载速度测试</h4>
            <p>通过从我们的服务器下载多个不同大小的文件块，记录下载时间和文件大小，计算平均下载速度。结果以兆比特每秒(Mbps)为单位显示。</p>
          </div>
          
          <div class="method-card">
            <div class="method-icon">↑</div>
            <h4>上传速度测试</h4>
            <p>通过向我们的服务器上传多个不同大小的文件块，记录上传时间和文件大小，计算平均上传速度。结果以兆比特每秒(Mbps)为单位显示。</p>
          </div>
          
          <div class="method-card">
            <div class="method-icon">⟳</div>
            <h4>延迟测试</h4>
            <p>使用ICMP协议发送多个Ping请求到我们的服务器，记录往返时间(RTT)。结果以毫秒(ms)为单位显示，数值越低表示延迟越小。</p>
          </div>
          
          <div class="method-card">
            <div class="method-icon">⇅</div>
            <h4>抖动测试</h4>
            <p>计算连续Ping请求之间的延迟差异，取其标准差或平均绝对偏差作为抖动值。结果以毫秒(ms)为单位显示，数值越低表示连接越稳定。</p>
          </div>
          
          <div class="method-card">
            <div class="method-icon">⊗</div>
            <h4>丢包率测试</h4>
            <p>统计发送的Ping请求数量和收到的响应数量，计算丢包率。结果以百分比(%)为单位显示，数值越低表示连接越可靠。</p>
          </div>
        </div>
      </div>
      
      <div class="section">
        <h3>常见问题</h3>
        <div class="faq-list">
          <div class="faq-item" v-for="(item, index) in faqItems" :key="index">
            <div class="faq-question" @click="toggleFaq(index)">
              {{ item.question }}
              <span class="toggle-icon">{{ item.open ? '−' : '+' }}</span>
            </div>
            <div class="faq-answer" v-show="item.open">
              {{ item.answer }}
            </div>
          </div>
        </div>
      </div>
      
      <div class="section">
        <h3>技术支持</h3>
        <p>如果您在使用过程中遇到任何问题，或者有任何建议和反馈，请通过以下方式联系我们：</p>
        <div class="contact-info">
          <div class="contact-item">
            <div class="contact-icon">✉️</div>
            <div class="contact-text">
              <strong>电子邮件：</strong>
              <a href="mailto:support@speedtest.example.com">support@speedtest.example.com</a>
            </div>
          </div>
          <div class="contact-item">
            <div class="contact-icon">🌐</div>
            <div class="contact-text">
              <strong>官方网站：</strong>
              <a href="https://speedtest.example.com" target="_blank">https://speedtest.example.com</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const faqItems = ref([
  {
    question: '为什么我的测试结果与其他网速测试工具不同？',
    answer: '不同的网速测试工具可能使用不同的测试方法和服务器位置，这会导致结果有所差异。此外，网络条件随时间变化，也会影响测试结果。建议进行多次测试并取平均值，以获得更准确的评估。',
    open: false
  },
  {
    question: '如何提高我的网络速度？',
    answer: '提高网络速度的方法包括：重启路由器和调制解调器、更换DNS服务器、减少同时连接的设备数量、升级网络设备、联系您的互联网服务提供商升级套餐等。具体建议请参考测试结果页面的优化建议。',
    open: false
  },
  {
    question: '测试需要多长时间？',
    answer: '完整的测试通常需要30-60秒，具体时间取决于您的网络状况。测试过程中，系统会依次测量延迟、下载速度、上传速度和丢包率。',
    open: false
  },
  {
    question: '测试会消耗多少流量？',
    answer: '一次完整的测试大约会消耗10-20MB的数据流量。如果您使用的是流量计费的网络连接，请注意这一点。',
    open: false
  },
  {
    question: '为什么我应该定期测试我的网络？',
    answer: '定期测试网络可以帮助您监控网络性能的变化，及时发现问题，并验证网络优化措施的效果。建议每周或在遇到网络问题时进行测试。',
    open: false
  }
])

const toggleFaq = (index) => {
  faqItems.value[index].open = !faqItems.value[index].open
}
</script>

<style scoped>
.about-container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 1rem;
}

.about-header {
  text-align: center;
  margin-bottom: 2rem;
}

.version {
  color: #666;
  font-style: italic;
}

.section {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
  margin-bottom: 2rem;
}

.section h3 {
  margin-bottom: 1.5rem;
  color: var(--primary-color);
  border-bottom: 1px solid #eee;
  padding-bottom: 0.5rem;
}

.method-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

.method-card {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
}

.method-icon {
  font-size: 2rem;
  margin-bottom: 1rem;
  color: var(--primary-color);
}

.method-card h4 {
  margin-bottom: 1rem;
}

.method-card p {
  color: #666;
  font-size: 0.9rem;
}

.faq-list {
  border-radius: 8px;
  overflow: hidden;
}

.faq-item {
  border-bottom: 1px solid #eee;
}

.faq-item:last-child {
  border-bottom: none;
}

.faq-question {
  padding: 1rem;
  font-weight: bold;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: background-color 0.2s;
}

.faq-question:hover {
  background-color: #f8f9fa;
}

.toggle-icon {
  font-size: 1.2rem;
  color: var(--primary-color);
}

.faq-answer {
  padding: 0 1rem 1rem 1rem;
  color: #666;
}

.contact-info {
  margin-top: 1.5rem;
}

.contact-item {
  display: flex;
  align-items: center;
  margin-bottom: 1rem;
}

.contact-icon {
  font-size: 1.5rem;
  margin-right: 1rem;
}

.contact-text a {
  color: var(--primary-color);
  text-decoration: none;
}

.contact-text a:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .method-cards {
    grid-template-columns: 1fr;
  }
}
</style>