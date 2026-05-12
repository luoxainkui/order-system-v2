<script setup>
import StatCard from '@/components/common/StatCard.vue'
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

// 注册 VChart
import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, PieChart } from 'echarts/charts'
import {
  TitleComponent, TooltipComponent, LegendComponent, GridComponent,
} from 'echarts/components'

use([CanvasRenderer, LineChart, PieChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const stats = ref(null)
const loading = ref(true)

// 趋势折线图选项
const lineOption = reactive({
  tooltip: { trigger: 'axis' },
  legend: { top: 0, right: 0 },
  grid: { left: 48, right: 16, top: 36, bottom: 24 },
  xAxis: { type: 'category', data: [], axisLine: { lineStyle: { color: '#ccc' } } },
  yAxis: { type: 'value', splitLine: { lineStyle: { color: '#f0f0f0' } } },
  series: [
    { name: '销售额', type: 'line', data: [], smooth: true, lineStyle: { width: 3, color: '#409EFF' }, symbol: 'none' },
    { name: '订单数', type: 'line', data: [], smooth: true, lineStyle: { width: 2, color: '#67C23A' }, symbol: 'none', yAxisIndex: 0 },
  ],
})

// 品类分布饼图选项
const pieOption = reactive({
  tooltip: { trigger: 'item' },
  legend: { orient: 'vertical', right: 0, top: 'center', itemWidth: 10, itemHeight: 10 },
  series: [
    {
      type: 'pie',
      radius: ['55%', '78%'],
      center: ['38%', '50%'],
      avoidLabelOverlap: false,
      label: { show: false },
      emphasis: { scaleSize: 8 },
      data: [],
      itemStyle: { borderColor: '#fff', borderWidth: 2 },
      color: ['#409EFF', '#67C23A', '#E6A23C', '#F56C6C', '#909399'],
    },
  ],
})

async function fetchStats() {
  loading.value = true
  const res = await api.getDashboardStats()
  stats.value = res.data
  loading.value = false
}

async function fetchCharts() {
  const [trendRes, cateRes] = await Promise.all([
    api.getDashboardTrend(),
    api.getCategoryDistribution(),
  ])
  // 折线图
  lineOption.xAxis.data = trendRes.data.dates
  lineOption.series[0].data = trendRes.data.revenue
  lineOption.series[1].data = trendRes.data.orders
  // 饼图
  pieOption.series[0].data = cateRes.data.names.map((n, i) => ({
    name: n,
    value: cateRes.data.values[i],
  }))
}

onMounted(() => { fetchStats(); fetchCharts() })
</script>

<template>
  <div class="page-container">
    <PageHeader title="仪表盘" description="订单管理系统数据总览" />

    <!-- 统计卡片 -->
    <div class="card-grid">
      <StatCard title="今日订单" :value="stats?.todayOrders ?? '-'" icon="Document" :trend="8" color="primary" />
      <StatCard title="总收入" :value="stats?.totalRevenue ?? '-'" icon="Money" :trend="12" color="success" />
      <StatCard title="客户总数" :value="stats?.totalCustomers ?? '-'" icon="UserFilled" :trend="5" color="info" />
      <StatCard title="库存预警" :value="stats?.warningStock ?? '-'" icon="WarningFilled" :trend="-3" color="warning" trend-label="较上周" />
    </div>

    <!-- 图表区 -->
    <el-row :gutter="20">
      <!-- 趋势折线图 -->
      <el-col :span="14">
        <div class="section-card chart-card">
          <h3 class="chart-title">近7日销售趋势</h3>
          <v-chart :option="lineOption" autoresize style="height: 300px" />
        </div>
      </el-col>

      <!-- 品类分布饼图 -->
      <el-col :span="10">
        <div class="section-card chart-card">
          <h3 class="chart-title">品类分布</h3>
          <v-chart :option="pieOption" autoresize style="height: 300px" />
        </div>
      </el-col>
    </el-row>

    <!-- 最新订单 -->
    <div class="section-card mt-lg">
      <h3 class="chart-title">最新订单</h3>
      <div v-for="i in 5" :key="i" class="recent-item">
        <el-avatar :size="36" icon="UserFilled" />
        <div class="recent-info">
          <div class="flex-between">
            <span class="text-primary" style="font-weight: 500;">{{ ['张三', '李四', '王五', '赵六', '陈七'][i-1] }}</span>
            <span style="font-weight: 600; color: var(--color-primary);">{{ ['¥ 1,280', '¥ 3,560', '¥ 890', '¥ 2,100', '¥ 4,520'][i-1] }}</span>
          </div>
          <span class="text-tertiary" style="font-size: 12px;">{{ ['2分钟前', '15分钟前', '32分钟前', '1小时前', '2小时前'][i-1] }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>export default { name: 'Dashboard' }</script>

<style scoped>
.chart-card { min-height: 320px; }
.chart-title {
  font-size: var(--font-size-base, 14px);
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: var(--spacing-base);
}

.recent-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  padding: var(--spacing-md) 0;
  border-bottom: 1px solid var(--color-border-light);
}
.recent-item:last-child { border-bottom: none; }
.recent-info { flex: 1; min-width: 0; }
</style>