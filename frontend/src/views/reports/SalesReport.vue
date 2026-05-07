<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import StatCard from '@/components/common/StatCard.vue'
import { api } from '@/api'

const loading = ref(false)
const stats = reactive({
  totalRevenue: 0,
  totalOrders: 0,
  avgOrderValue: 0,
  growth: 0,
})
const chartData = ref([])
const categoryData = ref({ names: [], values: [] })

async function fetchData() {
  loading.value = true
  const res = await api.getSalesReport()
  stats.totalRevenue = res.data.totalRevenue
  stats.totalOrders = res.data.totalOrders
  stats.avgOrderValue = res.data.avgOrderValue
  stats.growth = res.data.growthRate

  // 将 { dates:[], values:[] } 转换为表格数组
  const raw = res.data.revenueChart
  chartData.value = raw.dates.map((date, i) => ({
    date,
    revenue: raw.values[i],
    orders: Math.floor(Math.random() * 100 + 50), // mock
    avgValue: Math.floor((raw.values[i] / (Math.floor(Math.random() * 100 + 50))) * 100) / 100,
  }))

  categoryData.value = res.data.categoryChart
  loading.value = false
}

onMounted(fetchData)
</script>

<template>
  <div class="page-container">
    <PageHeader title="销售报表" description="销售数据统计与分析" />
    <div v-loading="loading">
      <div class="stats-grid mb-lg">
        <StatCard title="总销售额" :value="'¥' + stats.totalRevenue" icon="Money" color="var(--color-primary)" />
        <StatCard title="总订单数" :value="stats.totalOrders" unit="单" icon="Document" color="var(--color-success)" />
        <StatCard title="客单价" :value="'¥' + stats.avgOrderValue" icon="TrendCharts" color="var(--color-warning)" />
        <StatCard title="环比增长" :value="stats.growth + '%'" icon="Top" color="var(--color-info)" />
      </div>
      <div class="section-card">
        <h3 style="margin-bottom: 16px;">近7天销售趋势</h3>
        <el-table :data="chartData" border>
          <el-table-column prop="date" label="日期" width="140" />
          <el-table-column prop="revenue" label="销售额" width="180" align="right">
            <template #default="{ row }">¥ {{ row.revenue }}</template>
          </el-table-column>
          <el-table-column prop="orders" label="订单数" width="100" align="center" />
          <el-table-column prop="avgValue" label="客单价" width="180" align="right">
            <template #default="{ row }">¥ {{ row.avgValue }}</template>
          </el-table-column>
        </el-table>
      </div>
    </div>
  </div>
</template>

<script>export default { name: 'SalesReport' }</script>