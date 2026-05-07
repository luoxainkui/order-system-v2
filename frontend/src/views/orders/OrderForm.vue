<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const route = useRoute()
const router = useRouter()
const isEdit = computed(() => route.name === 'OrderEdit')
const orderId = computed(() => route.params.id)

const formRef = ref(null)
const saving = ref(false)
const loading = ref(false)

const form = reactive({
  customerName: '',
  phone: '',
  deliveryAddress: '',
  paymentMethod: 'wechat',
  status: 'pending',
  remark: '',
  items: [
    { productName: '', quantity: 1, price: '0.00' },
  ],
})

const totalAmount = computed(() =>
  form.items
    .reduce((sum, item) => sum + (Number(item.price) || 0) * (Number(item.quantity) || 0), 0)
    .toFixed(2)
)

const rules = {
  customerName: [{ required: true, message: '请输入客户姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  deliveryAddress: [{ required: true, message: '请输入收货地址', trigger: 'blur' }],
}

async function loadOrder() {
  if (!isEdit.value) return
  loading.value = true
  const res = await api.getOrder(orderId.value)
  const data = res.data
  Object.assign(form, {
    customerName: data.customerName,
    phone: data.phone,
    deliveryAddress: data.deliveryAddress,
    paymentMethod: data.paymentMethod,
    status: data.status,
    remark: data.remark || '',
    items: data.items || [{ productName: '', quantity: 1, price: '0.00' }],
  })
  loading.value = false
}

function addItem() {
  form.items.push({ productName: '', quantity: 1, price: '0.00' })
}

function removeItem(index) {
  if (form.items.length <= 1) {
    ElMessage.warning('至少保留一个商品')
    return
  }
  form.items.splice(index, 1)
}

async function handleSubmit() {
  try {
    await formRef.value.validate()
  } catch {
    return
  }
  saving.value = true
  const data = { ...form }
  if (isEdit.value) {
    await api.updateOrder(orderId.value, data)
    ElMessage.success('修改成功')
  } else {
    await api.createOrder(data)
    ElMessage.success('创建成功')
  }
  saving.value = false
  router.push('/orders')
}

function goBack() {
  router.push('/orders')
}

onMounted(loadOrder)
</script>

<template>
  <div class="page-container">
    <PageHeader :title="isEdit ? '编辑订单' : '新增订单'">
      <el-button @click="goBack">返回列表</el-button>
    </PageHeader>

    <div class="section-card" v-loading="loading">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px" label-position="right">
        <!-- 基本信息 -->
        <h3 class="form-section-title">基本信息</h3>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="客户姓名" prop="customerName">
              <el-input v-model="form.customerName" placeholder="请输入客户姓名" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="联系电话" prop="phone">
              <el-input v-model="form.phone" placeholder="请输入联系电话" />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="支付方式">
              <el-select v-model="form.paymentMethod" style="width: 100%;">
                <el-option label="微信支付" value="wechat" />
                <el-option label="支付宝" value="alipay" />
                <el-option label="银行卡" value="card" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="收货地址" prop="deliveryAddress">
          <el-input v-model="form.deliveryAddress" placeholder="请输入收货地址" />
        </el-form-item>

        <el-form-item v-if="isEdit" label="订单状态">
          <el-select v-model="form.status">
            <el-option label="待处理" value="pending" />
            <el-option label="处理中" value="processing" />
            <el-option label="已发货" value="shipped" />
            <el-option label="已完成" value="completed" />
            <el-option label="已取消" value="cancelled" />
          </el-select>
        </el-form-item>

        <!-- 商品明细 -->
        <h3 class="form-section-title">商品明细</h3>
        <div v-for="(item, index) in form.items" :key="index" class="order-item-row">
          <el-row :gutter="12" align="middle">
            <el-col :span="8">
              <el-form-item
                label="商品名称"
                :prop="`items.${index}.productName`"
                :rules="[{ required: true, message: '请输入商品名称', trigger: 'blur' }]"
              >
                <el-input v-model="item.productName" placeholder="请输入商品名称" />
              </el-form-item>
            </el-col>
            <el-col :span="5">
              <el-form-item label="数量">
                <el-input-number v-model="item.quantity" :min="1" :max="9999" controls-position="right" style="width: 100%;" />
              </el-form-item>
            </el-col>
            <el-col :span="5">
              <el-form-item label="单价">
                <el-input-number v-model="item.price" :min="0" :precision="2" controls-position="right" style="width: 100%;" />
              </el-form-item>
            </el-col>
            <el-col :span="4">
              <span class="item-subtotal">¥ {{ (item.quantity * item.price).toFixed(2) }}</span>
            </el-col>
            <el-col :span="2">
              <el-button text type="danger" @click="removeItem(index)">
                <el-icon><Delete /></el-icon>
              </el-button>
            </el-col>
          </el-row>
        </div>

        <el-button type="primary" link @click="addItem">
          <el-icon><Plus /></el-icon>
          添加商品
        </el-button>

        <!-- 汇总 -->
        <div class="order-summary">
          <span class="summary-label">订单总金额：</span>
          <span class="summary-value">¥ {{ totalAmount }}</span>
        </div>

        <!-- 备注 -->
        <el-form-item label="备注">
          <el-input v-model="form.remark" type="textarea" :rows="3" placeholder="请输入备注信息" />
        </el-form-item>

        <!-- 操作 -->
        <el-form-item>
          <el-button type="primary" :loading="saving" @click="handleSubmit">
            {{ isEdit ? '保存修改' : '创建订单' }}
          </el-button>
          <el-button @click="goBack">取消</el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script>
export default { name: 'OrderForm' }
</script>

<style scoped>
.form-section-title {
  font-size: var(--font-size-lg);
  font-weight: 600;
  color: var(--color-text);
  margin-bottom: var(--spacing-lg);
  padding-bottom: var(--spacing-sm);
  border-bottom: 2px solid var(--color-primary);
  display: inline-block;
}

.order-item-row {
  background: var(--color-bg);
  border-radius: var(--radius-base);
  padding: var(--spacing-md) var(--spacing-base) 0;
  margin-bottom: var(--spacing-sm);
}

.item-subtotal {
  font-size: var(--font-size-md);
  font-weight: 600;
  color: var(--color-primary);
}

.order-summary {
  text-align: right;
  padding: var(--spacing-lg) 0;
  border-top: 1px solid var(--color-border);
  margin: var(--spacing-lg) 0;
}

.summary-label {
  font-size: var(--font-size-base);
  color: var(--color-text-secondary);
}

.summary-value {
  font-size: var(--font-size-2xl);
  font-weight: 700;
  color: var(--color-primary);
  margin-left: var(--spacing-sm);
}
</style>