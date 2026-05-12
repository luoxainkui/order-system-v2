<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const loading = ref(false)
const list = ref([])
const total = ref(0)
const page = ref(1)
const size = ref(10)
const keyword = ref('')
// 输入框本地绑定，避免每次按键触发全组件树响应式追踪
const inputKeyword = ref('')

async function fetchList() {
  loading.value = true
  const res = await api.getStocks({ page: page.value, size: size.value, keyword: keyword.value })
  list.value = res.data.list
  total.value = res.data.total
  loading.value = false
}

function onSearch() { keyword.value = inputKeyword.value; page.value = 1; fetchList() }
function onSizeChange(v) { size.value = v; page.value = 1; fetchList() }
function onPageChange(v) { page.value = v; fetchList() }

const stockLevelMap = {
  sufficient: { text: '充足', type: 'success' },
  normal: { text: '正常', type: 'primary' },
  low: { text: '偏低', type: 'warning' },
  critical: { text: '告急', type: 'danger' },
}

onMounted(fetchList)
</script>

<template>
  <div class="page-container">
    <PageHeader title="库存管控" description="实时监控商品库存状态">
      <el-button type="primary"><el-icon><Plus /></el-icon>入库</el-button>
      <el-button><el-icon><Upload /></el-icon>出库</el-button>
    </PageHeader>

    <div class="section-card mb-lg">
      <el-form :inline="true">
        <el-form-item label="关键词"><el-input v-model="inputKeyword" placeholder="商品名称/SKU" clearable @keyup.enter="onSearch" /></el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch"><el-icon><Search /></el-icon>搜索</el-button>
          <el-button @click="inputKeyword=''; onSearch()">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="section-card">
      <el-table :data="list" stripe>
        <el-table-column prop="productName" label="商品名称" min-width="150" />
        <el-table-column prop="sku" label="SKU" width="120" />
        <el-table-column prop="currentStock" label="当前库存" width="100" align="center" />
        <el-table-column prop="safeStock" label="安全库存" width="100" align="center" />
        <el-table-column label="库存状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="stockLevelMap[row.stockLevel]?.type">{{ stockLevelMap[row.stockLevel]?.text }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="lastInTime" label="最近入库" width="180" />
        <el-table-column prop="lastOutTime" label="最近出库" width="180" />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default>
            <el-button link type="primary" size="small"><el-icon><Edit /></el-icon>调整</el-button>
            <el-button link type="primary" size="small"><el-icon><Clock /></el-icon>记录</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="flex-center mt-lg">
        <el-pagination v-model:current-page="page" v-model:page-size="size" :total="total" :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next, jumper" @size-change="onSizeChange" @current-change="onPageChange" />
      </div>
    </div>
  </div>
</template>

<script>export default { name: 'StockList' }</script>