<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const router = useRouter()
const loading = ref(false)
const list = ref([])
const total = ref(0)
const page = ref(1)
const size = ref(10)
const keyword = ref('')
const statusFilter = ref('')

// 输入框本地绑定，避免每次按键触发全组件树响应式追踪
const inputKeyword = ref('')
const inputStatus = ref('')

const statusMap = {
  pending: { text: '待处理', type: 'warning' },
  processing: { text: '处理中', type: 'primary' },
  shipped: { text: '已发货', type: 'success' },
  completed: { text: '已完成', type: 'info' },
  cancelled: { text: '已取消', type: 'danger' },
}

const paymentMap = {
  wechat: '微信支付',
  alipay: '支付宝',
  card: '银行卡',
}

async function fetchOrders() {
  loading.value = true
  const res = await api.getOrders({
    page: page.value,
    size: size.value,
    keyword: keyword.value,
    status: statusFilter.value,
  })
  list.value = res.data.list
  total.value = res.data.total
  loading.value = false
}

function onSearch() {
  // 仅在点击搜索时同步输入框值到查询参数
  keyword.value = inputKeyword.value
  statusFilter.value = inputStatus.value
  page.value = 1
  fetchOrders()
}

function onSizeChange(val) {
  size.value = val
  page.value = 1
  fetchOrders()
}

function onPageChange(val) {
  page.value = val
  fetchOrders()
}

function goCreate() {
  router.push('/orders/create')
}

function goDetail(id) {
  router.push(`/orders/${id}`)
}

function goEdit(id) {
  router.push(`/orders/${id}/edit`)
}

async function handleDelete(row) {
  try {
    await ElMessageBox.confirm(`确定删除订单 ${row.orderNo} 吗？`, '删除确认', {
      type: 'warning',
    })
    await api.deleteOrder(row.id)
    ElMessage.success('删除成功')
    fetchOrders()
  } catch {}
}

onMounted(fetchOrders)
</script>

<template>
  <div class="page-container">
    <PageHeader title="订单管理" description="查看和管理所有订单">
      <el-button type="primary" @click="goCreate">
        <el-icon><Plus /></el-icon>
        新增订单
      </el-button>
    </PageHeader>

    <!-- 搜索区 -->
    <div class="section-card mb-lg">
      <el-form :inline="true" class="search-form">
        <el-form-item label="关键词">
          <el-input
            v-model="inputKeyword"
            placeholder="订单号 / 客户名 / 手机号"
            clearable
            @keyup.enter="onSearch"
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="inputStatus" placeholder="全部" clearable>
            <el-option
              v-for="(s, k) in statusMap"
              :key="k"
              :label="s.text"
              :value="k"
            />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="inputKeyword = ''; inputStatus = ''; onSearch()">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 表格 -->
    <div class="section-card">
      <el-table :data="list" stripe>
        <el-table-column prop="orderNo" label="订单号" width="200" />
        <el-table-column prop="customerName" label="客户" width="100" />
        <el-table-column prop="phone" label="联系电话" width="140" />
        <el-table-column label="总金额" width="120" align="right">
          <template #default="{ row }">¥ {{ row.totalAmount }}</template>
        </el-table-column>
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="statusMap[row.status]?.type">
              {{ statusMap[row.status]?.text }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="支付方式" width="120">
          <template #default="{ row }">{{ paymentMap[row.paymentMethod] }}</template>
        </el-table-column>
        <el-table-column prop="createdAt" label="创建时间" min-width="180" />
        <el-table-column label="操作" width="240" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="goDetail(row.id)">
              <el-icon><View /></el-icon>
              详情
            </el-button>
            <el-button link type="primary" size="small" @click="goEdit(row.id)">
              <el-icon><Edit /></el-icon>
              编辑
            </el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)">
              <el-icon><Delete /></el-icon>
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="flex-center" style="margin-top: var(--spacing-lg);">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="size"
          :total="total"
          :page-sizes="[10, 20, 50]"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="onSizeChange"
          @current-change="onPageChange"
        />
      </div>
    </div>
  </div>
</template>

<script>
export default { name: 'OrderList' }
</script>

<style scoped>
.search-form {
  display: flex;
  align-items: flex-end;
  flex-wrap: wrap;
}
</style>