<template>
  <div class="home-container">
    <!-- 顶部导航栏 -->
    <nav class="navbar">
      <div class="nav-brand">MIROFISH</div>
      <div class="nav-links">
        <a href="https://github.com/666ghj/MiroFish" target="_blank" class="github-link">
          GitHub 홈페이지 방문 <span class="arrow">↗</span>
        </a>
      </div>
    </nav>

    <div class="main-content">
      <!-- 上半部分：Hero 区域 -->
      <section class="hero-section">
        <div class="hero-left">
          <div class="tag-row">
            <span class="orange-tag">간결하고 범용적인 집단 지성 엔진</span>
            <span class="version-text">/ v0.1-미리보기</span>
          </div>
          
          <h1 class="main-title">
            보고서를 업로드하면<br>
            <span class="gradient-text">즉시 미래를 시뮬레이션</span>
          </h1>
          
          <div class="hero-desc">
            <p>
              단 하나의 텍스트만으로도 <span class=”highlight-bold”>MiroFish</span>는 현실의 씨앗을 바탕으로 최대 <span class=”highlight-orange”>백만 에이전트</span>로 구성된 평행 세계를 완전 자동으로 생성합니다. 신의 시점에서 변수를 주입하고, 복잡한 집단 상호작용 속에서 동적 환경의 <span class=”highlight-code”>”국소 최적해”</span>를 탐색합니다
            </p>
            <p class="slogan-text">
              에이전트 군 속에서 미래를 예행 연습하고, 수많은 시뮬레이션 끝에 최선의 결정을 이끌어냅니다<span class="blinking-cursor">_</span>
            </p>
          </div>
           
          <div class="decoration-square"></div>
        </div>
        
        <div class="hero-right">
          <!-- Logo 区域 -->
          <div class="logo-container">
            <img src="../assets/logo/MiroFish_logo_left.jpeg" alt="MiroFish Logo" class="hero-logo" />
          </div>
          
          <button class="scroll-down-btn" @click="scrollToBottom">
            ↓
          </button>
        </div>
      </section>

      <!-- 下半部分：双栏布局 -->
      <section class="dashboard-section">
        <!-- 左栏：状态与步骤 -->
        <div class="left-panel">
          <div class="panel-header">
            <span class="status-dot">■</span> 시스템 상태
          </div>
          
          <h2 class="section-title">준비 완료</h2>
          <p class="section-desc">
            예측 엔진 대기 중 — 다수의 비정형 데이터를 업로드하여 시뮬레이션 시퀀스를 초기화할 수 있습니다
          </p>
          
          <!-- 数据指标卡片 -->
          <div class="metrics-row">
            <div class="metric-card">
              <div class="metric-value">저비용</div>
              <div class="metric-label">일반 시뮬레이션 평균 $5/회</div>
            </div>
            <div class="metric-card">
              <div class="metric-value">고가용성</div>
              <div class="metric-label">최대 백만 규모의 에이전트 시뮬레이션</div>
            </div>
          </div>

          <!-- 项目模拟步骤介绍 (新增区域) -->
          <div class="steps-container">
            <div class="steps-header">
               <span class="diamond-icon">◇</span> 워크플로우 시퀀스
            </div>
            <div class="workflow-list">
              <div class="workflow-item">
                <span class="step-num">01</span>
                <div class="step-info">
                  <div class="step-title">그래프 구축</div>
                  <div class="step-desc">현실 씨앗 추출 & 개체·집단 기억 주입 & GraphRAG 구축</div>
                </div>
              </div>
              <div class="workflow-item">
                <span class="step-num">02</span>
                <div class="step-info">
                  <div class="step-title">환경 구성</div>
                  <div class="step-desc">엔티티 관계 추출 & 페르소나 생성 & 환경 구성 에이전트 파라미터 주입</div>
                </div>
              </div>
              <div class="workflow-item">
                <span class="step-num">03</span>
                <div class="step-info">
                  <div class="step-title">시뮬레이션 시작</div>
                  <div class="step-desc">이중 플랫폼 병렬 시뮬레이션 & 예측 요구사항 자동 분석 & 동적 시계열 메모리 업데이트</div>
                </div>
              </div>
              <div class="workflow-item">
                <span class="step-num">04</span>
                <div class="step-info">
                  <div class="step-title">보고서 생성</div>
                  <div class="step-desc">보고서 에이전트가 풍부한 도구를 활용해 시뮬레이션 후 환경과 심층 상호작용</div>
                </div>
              </div>
              <div class="workflow-item">
                <span class="step-num">05</span>
                <div class="step-info">
                  <div class="step-title">심층 상호작용</div>
                  <div class="step-desc">시뮬레이션 세계 속 누구와도 대화 & 보고서 에이전트와 대화</div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 右栏：交互控制台 -->
        <div class="right-panel">
          <!-- 탭 스위처 -->
          <div class="tab-switcher">
            <button :class="['tab-btn', { active: activeTab === 'upload' }]" @click="activeTab = 'upload'">파일 업로드</button>
            <button :class="['tab-btn', { active: activeTab === 'research' }]" @click="activeTab = 'research'">자동 조사</button>
          </div>

          <div class="console-box">
            <!-- ===== 파일 업로드 탭 ===== -->
            <template v-if="activeTab === 'upload'">

            <!-- 上传区域 -->
            <div class="console-section">
              <div class="console-header">
                <span class="console-label">01 / 현실 씨앗</span>
                <span class="console-meta">지원 형식: PDF, MD, TXT</span>
              </div>
              
              <div 
                class="upload-zone"
                :class="{ 'drag-over': isDragOver, 'has-files': files.length > 0 }"
                @dragover.prevent="handleDragOver"
                @dragleave.prevent="handleDragLeave"
                @drop.prevent="handleDrop"
                @click="triggerFileInput"
              >
                <input
                  ref="fileInput"
                  type="file"
                  multiple
                  accept=".pdf,.md,.txt"
                  @change="handleFileSelect"
                  style="display: none"
                  :disabled="loading"
                />
                
                <div v-if="files.length === 0" class="upload-placeholder">
                  <div class="upload-icon">↑</div>
                  <div class="upload-title">파일을 드래그하여 업로드</div>
                  <div class="upload-hint">또는 클릭하여 파일 탐색</div>
                </div>
                
                <div v-else class="file-list">
                  <div v-for="(file, index) in files" :key="index" class="file-item">
                    <span class="file-icon">📄</span>
                    <span class="file-name">{{ file.name }}</span>
                    <button @click.stop="removeFile(index)" class="remove-btn">×</button>
                  </div>
                </div>
              </div>
            </div>

            <!-- 分割线 -->
            <div class="console-divider">
              <span>파라미터 입력</span>
            </div>

            <!-- 输入区域 -->
            <div class="console-section">
              <div class="console-header">
                <span class="console-label">>_ 02 / 시뮬레이션 프롬프트</span>
              </div>
              <div class="input-wrapper">
                <textarea
                  v-model="formData.simulationRequirement"
                  class="code-input"
                  placeholder="// 자연어로 시뮬레이션 또는 예측 요구사항을 입력하세요"
                  rows="6"
                  :disabled="loading"
                ></textarea>
                <div class="model-badge">엔진: MiroFish-V1.0</div>
              </div>
            </div>

            <!-- 启动按钮 -->
            <div class="console-section btn-section">
              <button
                class="start-engine-btn"
                @click="startSimulation"
                :disabled="!canSubmit || loading"
              >
                <span v-if="!loading">엔진 시작</span>
                <span v-else>초기화 중...</span>
                <span class="btn-arrow">→</span>
              </button>
            </div>

            </template><!-- end upload tab -->

            <!-- ===== 자동 조사 탭 ===== -->
            <template v-else>

            <!-- 주제 입력 -->
            <div class="console-section">
              <div class="console-header">
                <span class="console-label">>_ 웹 리서치 주제</span>
                <span class="console-meta">DuckDuckGo + LLM</span>
              </div>
              <div class="input-wrapper">
                <textarea
                  v-model="researchTopic"
                  class="code-input"
                  placeholder="// 조사할 주제를 입력하세요&#10;// 예: 삼성전자 2025년 실적 전망"
                  rows="3"
                  :disabled="researchLoading"
                ></textarea>
              </div>
            </div>

            <!-- 조사 시작 버튼 -->
            <div class="console-section btn-section">
              <button
                class="start-engine-btn"
                @click="startResearchTask"
                :disabled="!researchTopic.trim() || researchLoading"
              >
                <span v-if="!researchLoading">조사 시작</span>
                <span v-else>조사 중...</span>
                <span class="btn-arrow">→</span>
              </button>
            </div>

            <!-- 진행 로그 -->
            <div v-if="researchProgress.length > 0 || researchLoading" class="console-section">
              <div class="progress-log">
                <div v-for="(msg, i) in researchProgress" :key="i" class="progress-line">{{ msg }}</div>
                <div v-if="researchLoading" class="progress-line progress-blink">⟳ 처리 중...</div>
              </div>
            </div>

            <!-- 오류 -->
            <div v-if="researchError" class="console-section">
              <div class="research-error">{{ researchError }}</div>
            </div>

            <!-- 완료: 시뮬레이션 요구사항 + 시작 버튼 -->
            <template v-if="researchResult">
              <div class="console-section">
                <div class="result-badge">✓ {{ researchResult.filename }}</div>
              </div>
              <div class="console-divider"><span>시뮬레이션 요구사항</span></div>
              <div class="console-section">
                <div class="input-wrapper">
                  <textarea
                    v-model="formData.simulationRequirement"
                    class="code-input"
                    placeholder="// 시뮬레이션 또는 예측 요구사항을 입력하세요"
                    rows="4"
                  ></textarea>
                </div>
              </div>
              <div class="console-section btn-section">
                <button
                  class="start-engine-btn"
                  @click="startWithResearchFile"
                  :disabled="!formData.simulationRequirement.trim()"
                >
                  이 보고서로 시뮬레이션 시작
                  <span class="btn-arrow">→</span>
                </button>
              </div>
            </template>

            </template><!-- end research tab -->

          </div>
        </div>
      </section>

      <!-- 历史项目数据库 -->
      <HistoryDatabase />
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import HistoryDatabase from '../components/HistoryDatabase.vue'
import { startResearch, getResearchStatus } from '../api/research'

const router = useRouter()

// 表单数据
const formData = ref({
  simulationRequirement: '',
  // Financial Workbench 확장
  analysisMode: 'parallel',       // "parallel" | "financial_workbench"
  analysisQuestion: '',
  selectedPerspective: '',        // "bullish" | "bearish" | "contrarian"
  audienceScope: 'non_personalized',
  confidentialityMode: 'stateless_cloud',
  citationPolicyAck: false,
})

// 文件列表
const files = ref([])

// 状态
const loading = ref(false)
const error = ref('')
const isDragOver = ref(false)

// 文件输入引用
const fileInput = ref(null)

// 计算属性:是否可以提交
const canSubmit = computed(() => {
  return formData.value.simulationRequirement.trim() !== '' && files.value.length > 0
})

// 触发文件选择
const triggerFileInput = () => {
  if (!loading.value) {
    fileInput.value?.click()
  }
}

// 处理文件选择
const handleFileSelect = (event) => {
  const selectedFiles = Array.from(event.target.files)
  addFiles(selectedFiles)
}

// 处理拖拽相关
const handleDragOver = (e) => {
  if (!loading.value) {
    isDragOver.value = true
  }
}

const handleDragLeave = (e) => {
  isDragOver.value = false
}

const handleDrop = (e) => {
  isDragOver.value = false
  if (loading.value) return
  
  const droppedFiles = Array.from(e.dataTransfer.files)
  addFiles(droppedFiles)
}

// 添加文件
const addFiles = (newFiles) => {
  const validFiles = newFiles.filter(file => {
    const ext = file.name.split('.').pop().toLowerCase()
    return ['pdf', 'md', 'txt'].includes(ext)
  })
  files.value.push(...validFiles)
}

// 移除文件
const removeFile = (index) => {
  files.value.splice(index, 1)
}

// 탭 상태
const activeTab = ref('upload') // 'upload' | 'research'

// 자동 조사 상태
const researchTopic = ref('')
const researchLoading = ref(false)
const researchProgress = ref([])
const researchResult = ref(null)
const researchError = ref('')
let researchPollingId = null

const startResearchTask = async () => {
  if (!researchTopic.value.trim() || researchLoading.value) return
  researchLoading.value = true
  researchProgress.value = []
  researchResult.value = null
  researchError.value = ''

  try {
    const res = await startResearch(researchTopic.value.trim())
    const taskId = res.task_id
    researchPollingId = setInterval(async () => {
      try {
        const task = await getResearchStatus(taskId)
        researchProgress.value = task.progress || []
        if (task.status === 'completed') {
          clearInterval(researchPollingId)
          researchLoading.value = false
          researchResult.value = task.result
        } else if (task.status === 'failed') {
          clearInterval(researchPollingId)
          researchLoading.value = false
          researchError.value = task.error || '조사 중 오류가 발생했습니다'
        }
      } catch (e) {
        clearInterval(researchPollingId)
        researchLoading.value = false
        researchError.value = '상태 조회 실패: ' + (e?.message || '')
      }
    }, 2000)
  } catch (e) {
    researchLoading.value = false
    researchError.value = '조사 시작 실패: ' + (e?.response?.data?.error || e?.message || '')
  }
}

const startWithResearchFile = () => {
  if (!researchResult.value || !formData.value.simulationRequirement.trim()) return
  import('../store/pendingUpload.js').then(({ setPendingUpload }) => {
    setPendingUpload([], formData.value.simulationRequirement, {
      serverFilePaths: [researchResult.value.file_path],
    })
    router.push({ name: 'Process', params: { projectId: 'new' } })
  })
}

// 滚动到底部
const scrollToBottom = () => {
  window.scrollTo({
    top: document.body.scrollHeight,
    behavior: 'smooth'
  })
}

// 开始模拟 - 立即跳转，API调用在Process页面进行
const startSimulation = () => {
  if (!canSubmit.value || loading.value) return

  // 存储待上传的数据 (Financial Workbench 확장 필드 포함)
  import('../store/pendingUpload.js').then(({ setPendingUpload }) => {
    setPendingUpload(files.value, formData.value.simulationRequirement, {
      analysisMode: formData.value.analysisMode,
      analysisQuestion: formData.value.analysisQuestion,
      selectedPerspective: formData.value.selectedPerspective,
      audienceScope: formData.value.audienceScope,
      confidentialityMode: formData.value.confidentialityMode,
      citationPolicyAck: formData.value.citationPolicyAck,
    })

    // 立即跳转到Process页面（使用特殊标识表示新建项目）
    router.push({
      name: 'Process',
      params: { projectId: 'new' }
    })
  })
}
</script>

<style scoped>
/* 全局变量与重置 */
:root {
  --black: #000000;
  --white: #FFFFFF;
  --orange: #FF4500;
  --gray-light: #F5F5F5;
  --gray-text: #666666;
  --border: #E5E5E5;
  /* 
    使用 Space Grotesk 作为主要标题字体，JetBrains Mono 作为代码/标签字体
    确保已在 index.html 引入这些 Google Fonts 
  */
  --font-mono: 'JetBrains Mono', monospace;
  --font-sans: 'Space Grotesk', 'Noto Sans SC', system-ui, sans-serif;
  --font-cn: 'Noto Sans SC', system-ui, sans-serif;
}

.home-container {
  min-height: 100vh;
  background: var(--white);
  font-family: var(--font-sans);
  color: var(--black);
}

/* 顶部导航 */
.navbar {
  height: 60px;
  background: var(--black);
  color: var(--white);
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 40px;
}

.nav-brand {
  font-family: var(--font-mono);
  font-weight: 800;
  letter-spacing: 1px;
  font-size: 1.2rem;
}

.nav-links {
  display: flex;
  align-items: center;
}

.github-link {
  color: var(--white);
  text-decoration: none;
  font-family: var(--font-mono);
  font-size: 0.9rem;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: opacity 0.2s;
}

.github-link:hover {
  opacity: 0.8;
}

.arrow {
  font-family: sans-serif;
}

/* 主要内容区 */
.main-content {
  max-width: 1400px;
  margin: 0 auto;
  padding: 60px 40px;
}

/* Hero 区域 */
.hero-section {
  display: flex;
  justify-content: space-between;
  margin-bottom: 80px;
  position: relative;
}

.hero-left {
  flex: 1;
  padding-right: 60px;
}

.tag-row {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 25px;
  font-family: var(--font-mono);
  font-size: 0.8rem;
}

.orange-tag {
  background: var(--orange);
  color: var(--white);
  padding: 4px 10px;
  font-weight: 700;
  letter-spacing: 1px;
  font-size: 0.75rem;
}

.version-text {
  color: #999;
  font-weight: 500;
  letter-spacing: 0.5px;
}

.main-title {
  font-size: 4.5rem;
  line-height: 1.2;
  font-weight: 500;
  margin: 0 0 40px 0;
  letter-spacing: -2px;
  color: var(--black);
}

.gradient-text {
  background: linear-gradient(90deg, #000000 0%, #444444 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  display: inline-block;
}

.hero-desc {
  font-size: 1.05rem;
  line-height: 1.8;
  color: var(--gray-text);
  max-width: 640px;
  margin-bottom: 50px;
  font-weight: 400;
  text-align: justify;
}

.hero-desc p {
  margin-bottom: 1.5rem;
}

.highlight-bold {
  color: var(--black);
  font-weight: 700;
}

.highlight-orange {
  color: var(--orange);
  font-weight: 700;
  font-family: var(--font-mono);
}

.highlight-code {
  background: rgba(0, 0, 0, 0.05);
  padding: 2px 6px;
  border-radius: 2px;
  font-family: var(--font-mono);
  font-size: 0.9em;
  color: var(--black);
  font-weight: 600;
}

.slogan-text {
  font-size: 1.2rem;
  font-weight: 520;
  color: var(--black);
  letter-spacing: 1px;
  border-left: 3px solid var(--orange);
  padding-left: 15px;
  margin-top: 20px;
}

.blinking-cursor {
  color: var(--orange);
  animation: blink 1s step-end infinite;
  font-weight: 700;
}

@keyframes blink {
  0%, 100% { opacity: 1; }
  50% { opacity: 0; }
}

.decoration-square {
  width: 16px;
  height: 16px;
  background: var(--orange);
}

.hero-right {
  flex: 0.8;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: flex-end;
}

.logo-container {
  width: 100%;
  display: flex;
  justify-content: flex-end;
  padding-right: 40px;
}

.hero-logo {
  max-width: 500px; /* 调整logo大小 */
  width: 100%;
}

.scroll-down-btn {
  width: 40px;
  height: 40px;
  border: 1px solid var(--border);
  background: transparent;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--orange);
  font-size: 1.2rem;
  transition: all 0.2s;
}

.scroll-down-btn:hover {
  border-color: var(--orange);
}

/* Dashboard 双栏布局 */
.dashboard-section {
  display: flex;
  gap: 60px;
  border-top: 1px solid var(--border);
  padding-top: 60px;
  align-items: flex-start;
}

.dashboard-section .left-panel,
.dashboard-section .right-panel {
  display: flex;
  flex-direction: column;
}

/* 左侧面板 */
.left-panel {
  flex: 0.8;
}

.panel-header {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: #999;
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 20px;
}

.status-dot {
  color: var(--orange);
  font-size: 0.8rem;
}

.section-title {
  font-size: 2rem;
  font-weight: 520;
  margin: 0 0 15px 0;
}

.section-desc {
  color: var(--gray-text);
  margin-bottom: 25px;
  line-height: 1.6;
}

.metrics-row {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
}

.metric-card {
  border: 1px solid var(--border);
  padding: 20px 30px;
  min-width: 150px;
}

.metric-value {
  font-family: var(--font-mono);
  font-size: 1.8rem;
  font-weight: 520;
  margin-bottom: 5px;
}

.metric-label {
  font-size: 0.85rem;
  color: #999;
}

/* 项目模拟步骤介绍 */
.steps-container {
  border: 1px solid var(--border);
  padding: 30px;
  position: relative;
}

.steps-header {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: #999;
  margin-bottom: 25px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.diamond-icon {
  font-size: 1.2rem;
  line-height: 1;
}

.workflow-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.workflow-item {
  display: flex;
  align-items: flex-start;
  gap: 20px;
}

.step-num {
  font-family: var(--font-mono);
  font-weight: 700;
  color: var(--black);
  opacity: 0.3;
}

.step-info {
  flex: 1;
}

.step-title {
  font-weight: 520;
  font-size: 1rem;
  margin-bottom: 4px;
}

.step-desc {
  font-size: 0.85rem;
  color: var(--gray-text);
}

/* 右侧交互控制台 */
.right-panel {
  flex: 1.2;
}

.console-box {
  border: 1px solid #CCC; /* 外部实线 */
  padding: 8px; /* 内边距形成双重边框感 */
}

.console-section {
  padding: 20px;
}

.console-section.btn-section {
  padding-top: 0;
}

.console-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 15px;
  font-family: var(--font-mono);
  font-size: 0.75rem;
  color: #666;
}

.upload-zone {
  border: 1px dashed #CCC;
  height: 200px;
  overflow-y: auto;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s;
  background: #FAFAFA;
}

.upload-zone.has-files {
  align-items: flex-start;
}

.upload-zone:hover {
  background: #F0F0F0;
  border-color: #999;
}

.upload-placeholder {
  text-align: center;
}

.upload-icon {
  width: 40px;
  height: 40px;
  border: 1px solid #DDD;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 15px;
  color: #999;
}

.upload-title {
  font-weight: 500;
  font-size: 0.9rem;
  margin-bottom: 5px;
}

.upload-hint {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  color: #999;
}

.file-list {
  width: 100%;
  padding: 15px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.file-item {
  display: flex;
  align-items: center;
  background: var(--white);
  padding: 8px 12px;
  border: 1px solid #EEE;
  font-family: var(--font-mono);
  font-size: 0.85rem;
}

.file-name {
  flex: 1;
  margin: 0 10px;
}

.remove-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.2rem;
  color: #999;
}

.console-divider {
  display: flex;
  align-items: center;
  margin: 10px 0;
}

.console-divider::before,
.console-divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: #EEE;
}

.console-divider span {
  padding: 0 15px;
  font-family: var(--font-mono);
  font-size: 0.7rem;
  color: #BBB;
  letter-spacing: 1px;
}

.input-wrapper {
  position: relative;
  border: 1px solid #DDD;
  background: #FAFAFA;
}

.code-input {
  width: 100%;
  border: none;
  background: transparent;
  padding: 20px;
  font-family: var(--font-mono);
  font-size: 0.9rem;
  line-height: 1.6;
  resize: vertical;
  outline: none;
  min-height: 150px;
}

.model-badge {
  position: absolute;
  bottom: 10px;
  right: 15px;
  font-family: var(--font-mono);
  font-size: 0.7rem;
  color: #AAA;
}

.start-engine-btn {
  width: 100%;
  background: var(--black);
  color: var(--white);
  border: none;
  padding: 20px;
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 1.1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  cursor: pointer;
  transition: all 0.3s ease;
  letter-spacing: 1px;
  position: relative;
  overflow: hidden;
}

/* 可点击状态（非禁用） */
.start-engine-btn:not(:disabled) {
  background: var(--black);
  border: 1px solid var(--black);
  animation: pulse-border 2s infinite;
}

.start-engine-btn:hover:not(:disabled) {
  background: var(--orange);
  border-color: var(--orange);
  transform: translateY(-2px);
}

.start-engine-btn:active:not(:disabled) {
  transform: translateY(0);
}

.start-engine-btn:disabled {
  background: #E5E5E5;
  color: #999;
  cursor: not-allowed;
  transform: none;
  border: 1px solid #E5E5E5;
}

/* 引导动画：微妙的边框脉冲 */
@keyframes pulse-border {
  0% { box-shadow: 0 0 0 0 rgba(0, 0, 0, 0.2); }
  70% { box-shadow: 0 0 0 6px rgba(0, 0, 0, 0); }
  100% { box-shadow: 0 0 0 0 rgba(0, 0, 0, 0); }
}

/* 탭 스위처 */
.tab-switcher {
  display: flex;
  margin-bottom: 8px;
  border: 1px solid #CCC;
  overflow: hidden;
}

.tab-btn {
  flex: 1;
  padding: 10px 16px;
  background: #FAFAFA;
  border: none;
  font-family: var(--font-mono);
  font-size: 0.8rem;
  font-weight: 600;
  color: #999;
  cursor: pointer;
  transition: all 0.15s;
  letter-spacing: 0.5px;
}

.tab-btn + .tab-btn {
  border-left: 1px solid #CCC;
}

.tab-btn.active {
  background: var(--black);
  color: var(--white);
}

.tab-btn:hover:not(.active) {
  background: #F0F0F0;
  color: #555;
}

/* 진행 로그 */
.progress-log {
  background: #0D1117;
  border: 1px solid #30363D;
  padding: 14px 16px;
  max-height: 180px;
  overflow-y: auto;
  border-radius: 2px;
}

.progress-line {
  font-family: var(--font-mono);
  font-size: 0.78rem;
  color: #58A6FF;
  line-height: 1.7;
}

@keyframes blink-text {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.3; }
}

.progress-blink {
  color: #7EE787;
  animation: blink-text 1.2s ease-in-out infinite;
}

/* 오류 */
.research-error {
  font-family: var(--font-mono);
  font-size: 0.82rem;
  color: #CF222E;
  background: #FFF0F0;
  border: 1px solid #FFCDD2;
  padding: 10px 14px;
}

/* 완료 배지 */
.result-badge {
  font-family: var(--font-mono);
  font-size: 0.82rem;
  color: #1A7F37;
  background: #F0FFF4;
  border: 1px solid #C6E6CB;
  padding: 10px 14px;
  font-weight: 600;
}

/* 响应式适配 */
@media (max-width: 1024px) {
  .dashboard-section {
    flex-direction: column;
  }
  
  .hero-section {
    flex-direction: column;
  }
  
  .hero-left {
    padding-right: 0;
    margin-bottom: 40px;
  }
  
  .hero-logo {
    max-width: 200px;
    margin-bottom: 20px;
  }
}
</style>
