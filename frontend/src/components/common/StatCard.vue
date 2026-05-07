<script setup>
/**
 * 统计卡片组件 - 公共组件层
 * 用于仪表盘展示关键指标
 */
const props = defineProps({
  title: { type: String, required: true },
  value: { type: [String, Number], required: true },
  icon: { type: String, default: 'TrendCharts' },
  trend: { type: Number, default: 0 },      // 正数为上涨%, 负数为下跌%
  trendLabel: { type: String, default: '较昨日' },
  color: { type: String, default: 'primary' }, // primary | success | warning | danger | info
})

const colorMap = {
  primary: { bg: 'var(--color-primary-bg)', icon: 'var(--color-primary)' },
  success: { bg: 'var(--color-success-bg)', icon: 'var(--color-success)' },
  warning: { bg: 'var(--color-warning-bg)', icon: 'var(--color-warning)' },
  danger:  { bg: 'var(--color-danger-bg)',  icon: 'var(--color-danger)' },
  info:    { bg: 'var(--color-info-bg)',    icon: 'var(--color-info)' },
}

const currentColor = computed(() => colorMap[props.color] || colorMap.primary)
const trendType = computed(() => props.trend >= 0 ? 'up' : 'down')
const trendIcon = computed(() => props.trend >= 0 ? 'Top' : 'Bottom')
</script>

<template>
  <div class="stat-card">
    <div class="stat-icon" :style="{ background: currentColor.bg, color: currentColor.icon }">
      <el-icon :size="24">
        <component :is="icon" />
      </el-icon>
    </div>

    <div class="stat-body">
      <div class="stat-title">{{ title }}</div>
      <div class="stat-value">{{ value }}</div>
      <div v-if="trend !== 0" class="stat-trend" :class="trendType">
        <el-icon :size="14"><component :is="trendIcon" /></el-icon>
        <span>{{ Math.abs(trend) }}%</span>
        <span class="stat-trend-label">{{ trendLabel }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.stat-card {
  background: var(--color-card);
  border-radius: var(--radius-base);
  border: 1px solid var(--color-border);
  padding: var(--spacing-lg);
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-base);
  transition: box-shadow var(--transition-base);
}

.stat-card:hover {
  box-shadow: var(--shadow-md);
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: var(--radius-base);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-body {
  flex: 1;
  min-width: 0;
}

.stat-title {
  font-size: var(--font-size-sm);
  color: var(--color-text-secondary);
  margin-bottom: var(--spacing-xs);
}

.stat-value {
  font-size: var(--font-size-3xl);
  font-weight: 700;
  color: var(--color-text);
  line-height: 1.2;
  margin-bottom: var(--spacing-xs);
}

.stat-trend {
  display: inline-flex;
  align-items: center;
  gap: 2px;
  font-size: var(--font-size-xs);
  font-weight: 500;
}

.stat-trend.up {
  color: var(--color-success);
}

.stat-trend.down {
  color: var(--color-danger);
}

.stat-trend-label {
  color: var(--color-text-tertiary);
  font-weight: 400;
  margin-left: 2px;
}
</style>