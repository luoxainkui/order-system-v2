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
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)

const form = reactive({
  id: null,
  name: '',
  phone: '',
  email: '',
  company: '',
  address: '',
})

const rules = {
  name: [{ required: true, message: '请输入客户姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
}

async function fetchList() {
  loading.value = true
  const res = await api.getCustomers({ page: page.value, size: size.value, keyword: keyword.value })
  list.value = res.data.list
  total.value = res.data.total
  loading.value = false
}

function onSearch() { keyword.value = inputKeyword.value; page.value = 1; fetchList() }
function onSizeChange(v) { size.value = v; page.value = 1; fetchList() }
function onPageChange(v) { page.value = v; fetchList() }

function openCreate() {
  Object.assign(form, { id: null, name: '', phone: '', email: '', company: '', address: '' })
  isEdit.value = false
  dialogVisible.value = true
}

function openEdit(row) {
  Object.assign(form, { id: row.id, name: row.name, phone: row.phone, email: row.email, company: row.company || '', address: row.address || '' })
  isEdit.value = true
  dialogVisible.value = true
}

async function handleSave() {
  try { await formRef.value.validate() } catch { return }
  if (isEdit.value) {
    await api.updateCustomer(form.id, { name: form.name, phone: form.phone, email: form.email, company: form.company, address: form.address })
    ElMessage.success('修改成功')
  } else {
    await api.createCustomer({ name: form.name, phone: form.phone, email: form.email, company: form.company, address: form.address })
    ElMessage.success('添加成功')
  }
  dialogVisible.value = false
  fetchList()
}

async function handleDelete(row) {
  try { await ElMessageBox.confirm(`确定删除客户 ${row.name}?`, '删除确认', { type: 'warning' }) } catch { return }
  await api.deleteCustomer(row.id)
  ElMessage.success('删除成功')
  fetchList()
}

onMounted(fetchList)
</script>

<template>
  <div class="page-container">
    <PageHeader title="客户管理" description="管理系统中的客户信息">
      <el-button type="primary" @click="openCreate">
        <el-icon><Plus /></el-icon>添加客户
      </el-button>
    </PageHeader>

    <div class="section-card mb-lg">
      <el-form :inline="true">
        <el-form-item label="关键词">
          <el-input v-model="inputKeyword" placeholder="姓名/手机号" clearable @keyup.enter="onSearch" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch"><el-icon><Search /></el-icon>搜索</el-button>
          <el-button @click="inputKeyword=''; onSearch()">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <div class="section-card">
      <el-table :data="list" stripe>
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="email" label="邮箱" width="200" />
        <el-table-column prop="company" label="公司" min-width="150" />
        <el-table-column prop="totalOrders" label="订单数" width="80" align="center" />
        <el-table-column label="消费总额" width="130" align="right">
          <template #default="{ row }">¥ {{ row.totalAmount }}</template>
        </el-table-column>
        <el-table-column prop="createdAt" label="注册时间" width="180" />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="openEdit(row)"><el-icon><Edit /></el-icon>编辑</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)"><el-icon><Delete /></el-icon>删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="flex-center mt-lg">
        <el-pagination v-model:current-page="page" v-model:page-size="size" :total="total" :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next, jumper" @size-change="onSizeChange" @current-change="onPageChange" />
      </div>
    </div>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑客户' : '添加客户'" width="520px">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="姓名" prop="name"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="手机号" prop="phone"><el-input v-model="form.phone" /></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item>
        <el-form-item label="公司"><el-input v-model="form.company" /></el-form-item>
        <el-form-item label="地址"><el-input v-model="form.address" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script>export default { name: 'CustomerList' }</script>