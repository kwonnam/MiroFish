<template>
  <div class="trace-accordion">
    <div class="user-summary">
      <p>{{ userSummary }}</p>
    </div>

    <details class="audit-details">
      <summary class="audit-summary">
        감사 추적 ({{ auditTrace.length }} 단계)
      </summary>

      <div class="steps-list">
        <div
          v-for="(step, idx) in auditTrace"
          :key="idx"
          class="audit-step"
          :class="{ 'step-conflict': step.conflict_point === true }"
        >
          <div class="step-header">
            <span class="agent-badge">{{ step.agent_id }}</span>
            <span class="step-index">{{ String(idx + 1).padStart(2, '0') }}</span>
          </div>
          <p class="step-summary">{{ step.summary }}</p>
        </div>
      </div>
    </details>
  </div>
</template>

<script setup>
defineProps({
  userSummary: {
    type: String,
    default: ''
  },
  auditTrace: {
    type: Array,
    default: () => []
  }
})
</script>

<style scoped>
.trace-accordion {
  font-family: 'Space Grotesk', sans-serif;
  background: #ffffff;
}

.user-summary {
  background: #f9f9f9;
  border: 1px solid #EAEAEA;
  border-radius: 8px;
  padding: 16px 20px;
  margin-bottom: 12px;
}

.user-summary p {
  font-size: 14px;
  color: #222222;
  line-height: 1.7;
  margin: 0;
}

.audit-details {
  border: 1px solid #EAEAEA;
  border-radius: 8px;
  overflow: hidden;
}

.audit-summary {
  display: flex;
  align-items: center;
  padding: 12px 18px;
  font-size: 13px;
  font-weight: 600;
  color: #555555;
  cursor: pointer;
  user-select: none;
  list-style: none;
  background: #fafafa;
  transition: background 0.15s;
}

.audit-summary::-webkit-details-marker {
  display: none;
}

.audit-summary::before {
  content: '▶';
  font-size: 10px;
  margin-right: 10px;
  color: #aaaaaa;
  transition: transform 0.2s ease;
  display: inline-block;
}

.audit-details[open] .audit-summary::before {
  transform: rotate(90deg);
}

.audit-summary:hover {
  background: #f3f3f3;
}

.steps-list {
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  border-top: 1px solid #EAEAEA;
}

.audit-step {
  border: 1px solid #EAEAEA;
  border-radius: 6px;
  padding: 12px 14px;
  background: #ffffff;
  border-left: 3px solid #EAEAEA;
  transition: border-left-color 0.15s;
}

.step-conflict {
  border-left: 3px solid #FF9800;
  background: #fffbf5;
}

.step-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 6px;
}

.agent-badge {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  font-weight: 700;
  background: #111111;
  color: #ffffff;
  padding: 2px 8px;
  border-radius: 4px;
  white-space: nowrap;
}

.step-conflict .agent-badge {
  background: #FF9800;
}

.step-index {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #cccccc;
  margin-left: auto;
}

.step-summary {
  font-size: 13px;
  color: #444444;
  line-height: 1.6;
  margin: 0;
}
</style>
