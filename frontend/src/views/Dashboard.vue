<script setup>
import StatCard from '@/components/common/StatCard.vue'
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const stats = ref(null)
const loading = ref(true)

async function fetchStats() {
  loading.value = true
  const res = await api.getDashboardStats()
  stats.value = res.data
  loading.value = false
}

onMounted(fetchStats)
</script>

<template>
  <div class="page-container">
    <PageHeader title="仪表盘" description="订单管理系统数据总览" />

    <!-- 统计卡片 -->
    <div class="card-grid">
      <StatCard
        title="今日订单"
        :value="stats?.todayOrders ?? '-'"
        icon="Document"
        :trend="8"
        color="primary"
      />
      <StatCard
        title="总收入"
        :value="stats?.totalRevenue ?? '-'"
        icon="Money"
        :trend="12"
        color="success"
      />
      <StatCard
        title="客户总数"
        :value="stats?.totalCustomers ?? '-'"
        icon="UserFilled"
        :trend="5"
        color="info"
      />
      <StatCard
        title="库存预警"
        :value="stats?.warningStock ?? '-'"
        icon="WarningFilled"
        :trend="-3"
        color="warning"
        trend-label="较上周"
      />
    </div>

    <!-- 内容区 -->
    <el-row :gutter="20">
      <el-col :span="14">
        <div class="section-card chart-card">
          <div class="chart-header flex-between mb-lg">
            <h3 class="text-primary" style="font-size: 16px; font-weight: 600;">近7日订单趋势</h3>
            <el-radio-group size="small" v-model="chartType" :value="chartType">
              <el-radio-button value="orders">订单数</el-radio-button>
              <el-radio-button value="amount">金额</el-radio-button>
            </el-radio-group>
          </div>
          <div class="chart-placeholder">
            <div class="chart-bars">
              <div
                v-for="i in 7"
                :key="i"
                class="chart-bar"
                :style="{ height: `${30 + Math.random() * 60}%` }"
              >
                <span class="bar-label">{{ ['06-01', '06-02', '06-03', '06-04', '06-05', '06-06', '06-07'][i-1] }}</span>
              </div>
            </div>
          </div>
        </div>
      </el-col>

      <el-col :span="10">
        <div class="section-card">
          <h3 class="text-primary mb-lg" style="font-size: 16px; font-weight: 600;">最新订单</h3>
          <div v-for="i in 5" :key="i" class="recent-item">
            <el-avatar :size="36" icon="UserFilled" />
            <div class="recent-info">
              <div class="flex-between">
                <span class="text-primary" style="font-weight: 500;">{{ ['张三', '李四', '王五', '赵六', '陈七'][i-1] }}</span>
                <span class="text-primary" style="font-weight: 600; color: var(--color-primary);">{{ ['¥ 1,280', '¥ 3,560', '¥ 890', '¥ 2,100', '¥ 4,520'][i-1] }}</span>
              </div>
              <span class="text-tertiary" style="font-size: 12px;">{{ ['2分钟前', '15分钟前', '32分钟前', '1小时前', '2小时前'][i-1] }}</span>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script>
export default { name: 'Dashboard' }
</script>

<style scoped>
.chart-card {
  min-height: 320px;
}

.chart-header {
  margin-bottom: var(--spacing-xl);
}

.chart-placeholder {
  height: 240px;
}

.chart-bars {
  display: flex;
  align-items: flex-end;
  justify-content: space-around;
  height: 100%;
  gap: var(--spacing-md);
  padding: 0 var(--spacing-base);
}

.chart-bar {
  flex: 1;
  background: linear-gradient(180deg, var(--color-primary-light) 0%, var(--color-primary) 100%);
  border-radius: var(--radius-sm) var(--radius-sm) 0 0;
  min-height: 20px;
  position: relative;
  transition: all var(--transition-base);
}

.chart-bar:hover {
  filter: brightness(1.1);
}

.bar-label {
  position: absolute;
  bottom: -22px;
  left: 50%;
  transform: translateX(-50%);
  font-size: var(--font-size-xs);
  color: var(--color-text-tertiary);
  white-space: nowrap;
}

.recent-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-md) 0;
  border-bottom: 1px solid var(--color-border-light);
}

.recent-item:last-child {
  border-bottom: none;
}

.recent-info {
  flex: 1;
  min-width: 0;
}
</style>