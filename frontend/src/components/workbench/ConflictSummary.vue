<template>
  <div class="conflict-summary">
    <h3 class="section-heading">{{ COPY.conflictPoints }}</h3>

    <div class="conflicts-list">
      <div
        v-for="(conflict, idx) in conflicts"
        :key="idx"
        class="conflict-card"
      >
        <!-- Empty state -->
        <template v-if="conflict.source_type === 'empty'">
          <p class="empty-message">{{ conflict.empty_reason || COPY.emptyConflict }}</p>
        </template>

        <!-- Normal conflict cards -->
        <template v-else>
          <div class="conflict-card-header">
            <span
              class="source-badge"
              :class="{
                'badge-fallback': conflict.source_type === 'red_flag_fallback',
                'badge-conflict': conflict.source_type === 'audit_conflict'
              }"
            >
              {{
                conflict.source_type === 'red_flag_fallback'
                  ? COPY.badgeFallback
                  : COPY.badgeConflict
              }}
            </span>
            <span class="conflict-topic">{{ conflict.topic }}</span>
          </div>

          <div class="views-row">
            <div class="view-block bull-view">
              <span class="view-label">강세</span>
              <p>{{ conflict.bull_view }}</p>
            </div>
            <div class="view-block bear-view">
              <span class="view-label">약세</span>
              <p>{{ conflict.bear_view }}</p>
            </div>
          </div>

          <div v-if="conflict.why_it_matters" class="why-matters">
            <span class="why-label">핵심 쟁점</span>
            <p>{{ conflict.why_it_matters }}</p>
          </div>

          <div
            v-if="conflict.disagreement_score !== null && conflict.disagreement_score !== undefined && conflict.disagreement_sample_size >= 3"
            class="score-row"
          >
            <div class="score-bar-track">
              <div
                class="score-bar-fill"
                :style="{ width: (conflict.disagreement_score * 100) + '%' }"
              ></div>
            </div>
            <span class="score-label">{{ Math.round(conflict.disagreement_score * 100) }}% 이견</span>
          </div>
        </template>
      </div>
    </div>
  </div>
</template>

<script setup>
import { COPY } from '../../constants/workbenchCopy.js'

defineProps({
  conflicts: {
    type: Array,
    default: () => []
  }
})
</script>

<style scoped>
.conflict-summary {
  font-family: 'Space Grotesk', sans-serif;
  background: #ffffff;
}

.section-heading {
  font-size: 13px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #999999;
  margin-bottom: 16px;
}

.conflicts-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.conflict-card {
  border: 1px solid #EAEAEA;
  border-radius: 8px;
  padding: 18px;
  background: #ffffff;
}

.empty-message {
  font-size: 13px;
  color: #aaaaaa;
  font-style: italic;
  text-align: center;
  padding: 8px 0;
}

.conflict-card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.source-badge {
  font-size: 11px;
  font-weight: 600;
  padding: 3px 10px;
  border-radius: 4px;
  white-space: nowrap;
  flex-shrink: 0;
}

.badge-fallback {
  background: #999999;
  color: #ffffff;
}

.badge-conflict {
  background: #FF9800;
  color: #ffffff;
}

.conflict-topic {
  font-size: 14px;
  font-weight: 600;
  color: #111111;
  line-height: 1.4;
}

.views-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 12px;
}

.view-block {
  padding: 12px;
  border-radius: 6px;
  border-left: 3px solid transparent;
}

.bull-view {
  background: #f0fdf4;
  border-left-color: #16a34a;
}

.bear-view {
  background: #fff8f6;
  border-left-color: #FF4500;
}

.view-label {
  display: block;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 6px;
  color: #777777;
}

.view-block p {
  font-size: 13px;
  color: #333333;
  line-height: 1.6;
  margin: 0;
}

.why-matters {
  background: #f9f9f9;
  border: 1px solid #EAEAEA;
  border-radius: 6px;
  padding: 10px 14px;
  margin-bottom: 12px;
}

.why-label {
  display: block;
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #FF4500;
  margin-bottom: 4px;
}

.why-matters p {
  font-size: 13px;
  color: #444444;
  line-height: 1.6;
  margin: 0;
}

.score-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 4px;
}

.score-bar-track {
  flex: 1;
  height: 5px;
  background: #EAEAEA;
  border-radius: 3px;
  overflow: hidden;
}

.score-bar-fill {
  height: 100%;
  background: #FF9800;
  border-radius: 3px;
  transition: width 0.4s ease;
}

.score-label {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #888888;
  white-space: nowrap;
}
</style>
