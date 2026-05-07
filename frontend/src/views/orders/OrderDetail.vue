<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const route = useRoute()
const router = useRouter()
const order = ref(null)
const loading = ref(true)

const statusMap = {
  pending: { text: '待处理', type: 'warning' },
  processing: { text: '处理中', type: 'primary' },
  shipped: { text: '已发货', type: 'success' },
  completed: { text: '已完成', type: 'info' },
  cancelled: { text: '已取消', type: 'danger' },
}

const paymentMap = { wechat: '微信支付', alipay: '支付宝', card: '银行卡' }

async function fetchOrder() {
  loading.value = true
  const res = await api.getOrder(route.params.id)
  order.value = res.data
  loading.value = false
}

function goBack() { router.push('/orders') }

onMounted(fetchOrder)
</script>

<template>
  <div class="page-container">
    <PageHeader title="订单详情">
      <el-button @click="goBack">返回列表</el-button>
    </PageHeader>

    <div class="section-card" v-loading="loading">
      <template v-if="order">
        <el-descriptions :column="3" border>
          <el-descriptions-item label="订单号">{{ order.orderNo }}</el-descriptions-item>
          <el-descriptions-item label="客户">{{ order.customerName }}</el-descriptions-item>
          <el-descriptions-item label="联系电话">{{ order.phone }}</el-descriptions-item>
          <el-descriptions-item label="订单状态">
            <el-tag :type="statusMap[order.status]?.type">{{ statusMap[order.status]?.text }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="支付方式">{{ paymentMap[order.paymentMethod] }}</el-descriptions-item>
          <el-descriptions-item label="创建时间">{{ order.createdAt }}</el-descriptions-item>
          <el-descriptions-item label="收货地址" :span="3">{{ order.deliveryAddress }}</el-descriptions-item>
          <el-descriptions-item v-if="order.remark" label="备注" :span="3">{{ order.remark }}</el-descriptions-item>
        </el-descriptions>

        <h3 style="margin-top: 24px; margin-bottom: 16px;">商品明细</h3>
        <el-table :data="order.items" border>
          <el-table-column prop="productName" label="商品名称" />
          <el-table-column prop="quantity" label="数量" width="100" align="center" />
          <el-table-column label="单价" width="140" align="right">
            <template #default="{ row }">¥ {{ row.price }}</template>
          </el-table-column>
          <el-table-column label="小计" width="140" align="right">
            <template #default="{ row }">¥ {{ (row.quantity * row.price).toFixed(2) }}</template>
          </el-table-column>
        </el-table>

        <div style="text-align: right; margin-top: 24px; font-size: 20px; font-weight: 700; color: var(--color-primary);">
          订单总金额：¥ {{ order.totalAmount }}
        </div>
      </template>
    </div>
  </div>
</template>

<script>export default { name: 'OrderDetail' }</script>