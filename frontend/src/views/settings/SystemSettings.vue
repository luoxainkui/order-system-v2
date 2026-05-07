<script setup>
import PageHeader from '@/components/common/PageHeader.vue'
import { api } from '@/api'

const loading = ref(false)
const saving = ref(false)

const form = reactive({
  siteName: 'OrderSys 订单管理系统',
  logo: '',
  contactPhone: '',
  contactEmail: '',
  orderAutoConfirmHours: 48,
  lowStockAlert: true,
  lowStockThreshold: 20,
  smsNotify: true,
  emailNotify: false,
  maintenanceMode: false,
})

async function fetchSettings() {
  loading.value = true
  const res = await api.getSystemSettings()
  Object.assign(form, res.data)
  loading.value = false
}

async function handleSave() {
  saving.value = true
  try {
    await api.updateSystemSettings({ ...form })
    ElMessage.success('系统配置保存成功')
  } finally {
    saving.value = false
  }
}

onMounted(fetchSettings)
</script>

<template>
  <div class="page-container">
    <PageHeader title="系统设置" description="配置系统全局参数" />

    <div class="section-card" v-loading="loading">
      <el-form :model="form" label-width="140px" style="max-width: 600px;">
        <el-divider content-position="left">基本设置</el-divider>

        <el-form-item label="系统名称">
          <el-input v-model="form.siteName" />
        </el-form-item>

        <el-form-item label="联系热线">
          <el-input v-model="form.contactPhone" placeholder="400-888-8888" />
        </el-form-item>

        <el-form-item label="联系邮箱">
          <el-input v-model="form.contactEmail" placeholder="admin@ordersys.com" />
        </el-form-item>

        <el-divider content-position="left">订单设置</el-divider>

        <el-form-item label="自动确认时长">
          <el-input-number v-model="form.orderAutoConfirmHours" :min="1" :max="168" /> 小时
        </el-form-item>

        <el-divider content-position="left">库存预警</el-divider>

        <el-form-item label="库存预警">
          <el-switch v-model="form.lowStockAlert" />
        </el-form-item>

        <el-form-item label="预警阈值">
          <el-input-number v-model="form.lowStockThreshold" :min="1" :max="1000" />
        </el-form-item>

        <el-divider content-position="left">通知设置</el-divider>

        <el-form-item label="短信通知">
          <el-switch v-model="form.smsNotify" />
        </el-form-item>

        <el-form-item label="邮件通知">
          <el-switch v-model="form.emailNotify" />
        </el-form-item>

        <el-divider content-position="left">系统维护</el-divider>

        <el-form-item label="维护模式">
          <el-switch v-model="form.maintenanceMode" />
          <span style="margin-left: 12px; color: var(--color-text-secondary); font-size: 13px;">
            开启后仅管理员可访问系统
          </span>
        </el-form-item>

        <el-form-item>
          <el-button type="primary" :loading="saving" @click="handleSave">
            <el-icon><Check /></el-icon>保存配置
          </el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script>export default { name: 'SystemSettings' }</script>