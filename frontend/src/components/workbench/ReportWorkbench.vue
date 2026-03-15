<template>
  <div class="workbench-container">
    <!-- Loading State -->
    <div v-if="loading" class="loading-screen">
      <div class="loading-ring"></div>
      <span class="loading-label">워크벤치 데이터 로딩 중...</span>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="error-screen">
      <span class="error-icon">!</span>
      <p class="error-message">{{ error }}</p>
    </div>

    <!-- Loaded Content -->
    <template v-else-if="workbenchData">
      <!-- Header -->
      <div class="workbench-header">
        <h2 class="event-summary">{{ workbenchData.event_summary }}</h2>
        <div class="meta-tags">
          <span
            v-for="ticker in workbenchData.tickers"
            :key="ticker"
            class="ticker-tag"
          >{{ ticker }}</span>
          <span class="analyst-count">
            {{ workbenchData.analysts_used?.length ?? 0 }}명의 애널리스트
          </span>
          <span v-if="workbenchData.generated_at" class="generated-at">
            {{ formatDate(workbenchData.generated_at) }}
          </span>
        </div>
      </div>

      <div class="workbench-divider"></div>

      <!-- Bull/Bear Columns -->
      <section class="workbench-section">
        <BullBearColumns
          :bull-case="workbenchData.bull_case"
          :red-flags="workbenchData.red_flags ?? []"
        />
      </section>

      <!-- Conflict Summary -->
      <section class="workbench-section">
        <ConflictSummary :conflicts="workbenchData.top_conflict_points ?? []" />
      </section>

      <!-- Citation Rail -->
      <section class="workbench-section">
        <CitationRail :items="workbenchData.evidence_graph ?? []" />
      </section>

      <!-- Trace Accordion -->
      <section class="workbench-section">
        <TraceAccordion
          :user-summary="workbenchData.user_visible_summary ?? ''"
          :audit-trace="workbenchData.internal_audit_trace ?? []"
        />
      </section>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getWorkbenchReport } from '../../api/report'
import BullBearColumns from './BullBearColumns.vue'
import ConflictSummary from './ConflictSummary.vue'
import CitationRail from './CitationRail.vue'
import TraceAccordion from './TraceAccordion.vue'

const props = defineProps({
  reportId: {
    type: String,
    required: true
  }
})

const workbenchData = ref(null)
const loading = ref(true)
const error = ref(null)

function formatDate(iso) {
  if (!iso) return ''
  try {
    return new Date(iso).toLocaleString('ko-KR', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    })
  } catch {
    return iso
  }
}

onMounted(async () => {
  try {
    const response = await getWorkbenchReport(props.reportId)
    workbenchData.value = response.data
  } catch (err) {
    error.value = err?.response?.data?.message ?? err?.message ?? '데이터를 불러오는데 실패했습니다.'
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.workbench-container {
  font-family: 'Space Grotesk', sans-serif;
  background: #ffffff;
  max-width: 960px;
  margin: 0 auto;
  padding: 32px 24px;
  display: flex;
  flex-direction: column;
  gap: 0;
}

/* Loading */
.loading-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 16px;
  padding: 80px 0;
}

.loading-ring {
  width: 36px;
  height: 36px;
  border: 3px solid #EAEAEA;
  border-top-color: #FF4500;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.loading-label {
  font-size: 13px;
  color: #999999;
}

/* Error */
.error-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 60px 0;
}

.error-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #FF4500;
  color: #ffffff;
  font-weight: 700;
  font-size: 18px;
}

.error-message {
  font-size: 14px;
  color: #666666;
  text-align: center;
  max-width: 400px;
  line-height: 1.6;
  margin: 0;
}

/* Header */
.workbench-header {
  padding-bottom: 20px;
}

.event-summary {
  font-size: 22px;
  font-weight: 700;
  color: #111111;
  line-height: 1.4;
  margin: 0 0 14px 0;
}

.meta-tags {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.ticker-tag {
  font-family: 'JetBrains Mono', monospace;
  font-size: 12px;
  font-weight: 700;
  background: #FF4500;
  color: #ffffff;
  padding: 3px 10px;
  border-radius: 4px;
}

.analyst-count {
  font-size: 12px;
  color: #888888;
  border: 1px solid #EAEAEA;
  padding: 3px 10px;
  border-radius: 4px;
}

.generated-at {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #bbbbbb;
  margin-left: auto;
}

.workbench-divider {
  height: 1px;
  background: #EAEAEA;
  margin-bottom: 28px;
}

/* Sections */
.workbench-section {
  margin-bottom: 28px;
}

.workbench-section:last-child {
  margin-bottom: 0;
}
</style>
