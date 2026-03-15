<template>
  <div class="citation-rail">
    <h3 class="section-heading">{{ COPY.evidence }}</h3>

    <div class="items-list">
      <div
        v-for="(item, idx) in items"
        :key="idx"
        class="citation-item"
      >
        <div class="item-top-row">
          <span
            class="license-badge"
            :class="{
              'license-public': item.license_status === 'public',
              'license-api': item.license_status === 'api_licensed',
              'license-unknown': item.license_status === 'unknown'
            }"
          >
            {{ licenseLabelMap[item.license_status] ?? item.license_status }}
          </span>
          <span class="freshness-tag">{{ item.freshness }}</span>
        </div>

        <!-- Unknown license: only show link -->
        <template v-if="item.license_status === 'unknown'">
          <a
            :href="item.source_uri"
            target="_blank"
            rel="noopener noreferrer"
            class="source-link"
          >{{ item.source_uri }}</a>
        </template>

        <!-- All other licenses: show snippet + link -->
        <template v-else>
          <p v-if="item.snippet" class="snippet-text">{{ item.snippet }}</p>
          <a
            :href="item.source_uri"
            target="_blank"
            rel="noopener noreferrer"
            class="source-link"
          >{{ item.source_uri }}</a>
        </template>
      </div>

      <div v-if="!items || items.length === 0" class="empty-state">
        근거 데이터가 없습니다.
      </div>
    </div>
  </div>
</template>

<script setup>
import { COPY } from '../../constants/workbenchCopy.js'

defineProps({
  items: {
    type: Array,
    default: () => []
  }
})

const licenseLabelMap = {
  public: '공개',
  api_licensed: 'API 라이선스',
  unknown: '알 수 없음'
}
</script>

<style scoped>
.citation-rail {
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

.items-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.citation-item {
  border: 1px solid #EAEAEA;
  border-radius: 8px;
  padding: 14px 16px;
  background: #fafafa;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.item-top-row {
  display: flex;
  align-items: center;
  gap: 8px;
}

.license-badge {
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.07em;
  padding: 2px 8px;
  border-radius: 4px;
  flex-shrink: 0;
}

.license-public {
  background: #dcfce7;
  color: #15803d;
}

.license-api {
  background: #dbeafe;
  color: #1d4ed8;
}

.license-unknown {
  background: #f3f4f6;
  color: #6b7280;
}

.freshness-tag {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #aaaaaa;
  margin-left: auto;
}

.snippet-text {
  font-size: 13px;
  color: #333333;
  line-height: 1.65;
  margin: 0;
  border-left: 3px solid #EAEAEA;
  padding-left: 10px;
}

.source-link {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11px;
  color: #FF4500;
  text-decoration: none;
  word-break: break-all;
  line-height: 1.4;
  transition: opacity 0.15s;
}

.source-link:hover {
  opacity: 0.75;
  text-decoration: underline;
}

.empty-state {
  font-size: 13px;
  color: #aaaaaa;
  font-style: italic;
  text-align: center;
  padding: 16px 0;
}
</style>
