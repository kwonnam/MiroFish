<template>
  <div class="bull-bear-columns">
    <div class="column bull-column">
      <div class="column-header bull-header">
        <span class="column-icon">▲</span>
        <h3>강세 케이스</h3>
      </div>
      <p class="bull-text">{{ bullCase }}</p>
    </div>

    <div class="column-divider"></div>

    <div class="column bear-column">
      <div class="column-header bear-header">
        <span class="column-icon">▼</span>
        <h3>위험 신호</h3>
      </div>
      <div class="red-flags-list">
        <div
          v-for="(flag, idx) in redFlags"
          :key="idx"
          class="red-flag-card"
        >
          <div class="flag-top-row">
            <span class="ticker-badge">{{ flag.signal_indicator }}</span>
            <span class="trigger-text">{{ flag.trigger_condition }}</span>
          </div>

          <div class="disagreement-row">
            <template v-if="flag.disagreement_sample_size < 3">
              <span class="insufficient-sample">표본 부족</span>
            </template>
            <template v-else>
              <div class="disagreement-bar-track">
                <div
                  class="disagreement-bar-fill"
                  :style="{ width: (flag.agent_disagreement_score * 100) + '%' }"
                ></div>
              </div>
              <span class="disagreement-score">{{ Math.round(flag.agent_disagreement_score * 100) }}%</span>
            </template>
          </div>

          <p class="flag-impact">{{ flag.impact }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  bullCase: {
    type: String,
    default: ''
  },
  redFlags: {
    type: Array,
    default: () => []
  }
})
</script>

<style scoped>
.bull-bear-columns {
  display: flex;
  gap: 0;
  border: 1px solid #EAEAEA;
  border-radius: 8px;
  overflow: hidden;
  font-family: 'Space Grotesk', sans-serif;
  background: #ffffff;
}

.column {
  flex: 1;
  padding: 24px;
}

.column-divider {
  width: 1px;
  background: #EAEAEA;
  flex-shrink: 0;
}

.column-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
}

.column-header h3 {
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}

.bull-header h3 {
  color: #16a34a;
}

.bear-header h3 {
  color: #FF4500;
}

.column-icon {
  font-size: 12px;
}

.bull-header .column-icon {
  color: #16a34a;
}

.bear-header .column-icon {
  color: #FF4500;
}

.bull-text {
  font-size: 14px;
  line-height: 1.7;
  color: #333333;
}

.red-flags-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.red-flag-card {
  background: #fafafa;
  border: 1px solid #EAEAEA;
  border-radius: 6px;
  padding: 14px;
}

.flag-top-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 10px;
}

.ticker-badge {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  font-weight: 700;
  background: #FF4500;
  color: #ffffff;
  padding: 2px 8px;
  border-radius: 4px;
  white-space: nowrap;
  flex-shrink: 0;
}

.trigger-text {
  font-size: 13px;
  color: #444444;
  line-height: 1.4;
}

.disagreement-row {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
  min-height: 18px;
}

.disagreement-bar-track {
  flex: 1;
  height: 6px;
  background: #EAEAEA;
  border-radius: 3px;
  overflow: hidden;
}

.disagreement-bar-fill {
  height: 100%;
  background: #FF4500;
  border-radius: 3px;
  transition: width 0.4s ease;
}

.disagreement-score {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #666666;
  min-width: 32px;
  text-align: right;
}

.insufficient-sample {
  font-size: 11px;
  color: #999999;
  font-style: italic;
}

.flag-impact {
  font-size: 12px;
  color: #666666;
  line-height: 1.5;
  margin: 0;
}
</style>
