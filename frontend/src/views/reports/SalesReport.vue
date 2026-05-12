<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import StatCard from '@/components/common/StatCard.vue'
import { api } from '@/api'

import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart, PieChart } from 'echarts/charts'
import {
  TitleComponent, TooltipComponent, LegendComponent, GridComponent,
} from 'echarts/components'

use([CanvasRenderer, LineChart, BarChart, PieChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const loading = ref(false)
const stats = reactive({
  totalRevenue: 0,
  totalOrders: 0,
  avgOrderValue: 0,
  growth: 0,
})

// 销售趋势折线图
const lineOption = reactive({
  tooltip: { trigger: 'axis' },
  legend: { top: 0, right: 0 },
  grid: { left: 48, right: 16, top: 36, bottom: 24 },
  xAxis: { type: 'category', data: [], axisLine: { lineStyle: { color: '#ccc' } } },
  yAxis: { type: 'value', splitLine: { lineStyle: { color: '#f0f0f0' } } },
  series: [
    { name: '销售额', type: 'line', data: [], smooth: true, areaStyle: { opacity: 0.08, color: '#409EFF' }, lineStyle: { width: 3, color: '#409EFF' }, symbol: 'emptyCircle', symbolSize: 6 },
  ],
})

// 品类分布柱状图
const barOption = reactive({
  tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
  grid: { left: 48, right: 16, top: 16, bottom: 24 },
  xAxis: { type: 'category', data: [], axisLine: { lineStyle: { color: '#ccc' } } },
  yAxis: { type: 'value', splitLine: { lineStyle: { color: '#f0f0f0' } } },
  series: [
    {
      type: 'bar',
      data: [],
      barWidth: '36%',
      itemStyle: {
        borderRadius: [6, 6, 0, 0],
        color: (params) => ['#409EFF', '#67C23A', '#E6A23C', '#F56C6C', '#909399', '#B37FEB'][params.dataIndex % 6],
      },
      label: { show: true, position: 'top', fontSize: 11, color: '#606266' },
    },
  ],
})

// 品类占比饼图
const pieOption = reactive({
  tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
  legend: { orient: 'vertical', right: 8, top: 'center', itemWidth: 10, itemHeight: 10 },
  series: [
    {
      type: 'pie',
      radius: ['50%', '75%'],
      center: ['40%', '50%'],
      avoidLabelOverlap: false,
      label: { show: false },
      emphasis: { scaleSize: 8 },
      data: [],
      itemStyle: { borderColor: '#fff', borderWidth: 2 },
      color: ['#409EFF', '#67C23A', '#E6A23C', '#F56C6C', '#909399', '#B37FEB'],
    },
  ],
})

async function fetchData() {
  loading.value = true
  const res = await api.getSalesReport()
  stats.totalRevenue = res.data.totalRevenue
  stats.totalOrders = res.data.totalOrders
  stats.avgOrderValue = res.data.avgOrderValue
  stats.growth = res.data.growthRate

  // 折线图
  lineOption.xAxis.data = res.data.revenueChart.dates
  lineOption.series[0].data = res.data.revenueChart.values

  // 柱状图 & 饼图
  const { names, values } = res.data.categoryChart
  barOption.xAxis.data = names
  barOption.series[0].data = values
  pieOption.series[0].data = names.map((n, i) => ({ name: n, value: values[i] }))

  loading.value = false
}

onMounted(fetchData)
</script>

<template>
  <div class="page-container">
    <PageHeader title="销售报表" description="销售数据统计与分析" />

    <!-- 统计卡片 -->
    <div class="stats-grid mb-lg">
      <StatCard title="总销售额" :value="'¥ ' + Number(stats.totalRevenue).toLocaleString()" icon="Money" color="var(--color-primary)" />
      <StatCard title="总订单数" :value="stats.totalOrders" unit="单" icon="Document" color="var(--color-success)" />
      <StatCard title="客单价" :value="'¥ ' + stats.avgOrderValue" icon="TrendCharts" color="var(--color-warning)" />
      <StatCard title="环比增长" :value="stats.growth + '%'" icon="Top" :trend="stats.growth" color="var(--color-info)" />
    </div>

    <!-- 折线图 + 柱状图 -->
    <el-row :gutter="20">
      <el-col :span="12">
        <div class="section-card">
          <h3 class="chart-title">近7日销售趋势</h3>
          <div style="position: relative; min-height: 300px;">
            <v-chart :option="lineOption" autoresize style="height: 300px" />
          </div>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="section-card">
          <h3 class="chart-title">各品类销售额</h3>
          <div style="position: relative; min-height: 300px;">
            <v-chart :option="barOption" autoresize style="height: 300px" />
          </div>
        </div>
      </el-col>
    </el-row>

    <!-- 饼图（品类占比） -->
    <div class="section-card mt-lg">
      <h3 class="chart-title">品类销售占比</h3>
      <div style="position: relative; min-height: 320px;">
        <v-chart :option="pieOption" autoresize style="height: 320px" />
      </div>
    </div>
  </div>
</template>

<script>export default { name: 'SalesReport' }</script>

<style scoped>
.chart-title {
  font-size: var(--font-size-base, 14px);
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: var(--spacing-base);
}
</style>