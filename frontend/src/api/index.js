import axios from 'axios'
import dayjs from 'dayjs'

/**
 * API 数据访问层
 * Axios 实例 + Mock 数据（演示用）
 */

const http = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

// 响应拦截
http.interceptors.response.use(
  (res) => res.data,
  (err) => {
    ElMessage.error(err.message || '请求失败')
    return Promise.reject(err)
  }
)

// ══════════════════════════════════════════════
// Mock 数据
// ══════════════════════════════════════════════

const now = dayjs()

function mockList(fn, count) {
  return Array.from({ length: count }, (_, i) => fn(i))
}

// Mock: 仪表盘统计
const mockDashboardStats = {
  todayOrders: 156,
  totalRevenue: '¥ 128,560',
  totalCustomers: 1283,
  warningStock: 23,
}

// Mock: 订单数据
const mockOrders = mockList((i) => ({
  id: 1000 + i,
  orderNo: `ORD${now.format('YYYYMMDD')}${String(1001 + i).slice(-4)}`,
  customerName: [
    '张三', '李四', '王五', '赵六', '陈七',
    '周八', '吴九', '郑十', '冯一', '钱二',
  ][i % 10],
  phone: `1380000${String(i).padStart(4, '0')}`,
  totalAmount: (Math.random() * 10000 + 100).toFixed(2),
  status: ['pending', 'processing', 'shipped', 'completed', 'cancelled'][i % 5],
  paymentMethod: ['wechat', 'alipay', 'card'][i % 3],
  createdAt: now.subtract(i, 'day').format('YYYY-MM-DD HH:mm:ss'),
  items: mockList(() => ({
    productName: ['iPhone 15', 'AirPods Pro', 'MacBook Pro', 'iPad Air', 'Apple Watch'][Math.floor(Math.random() * 5)],
    quantity: Math.floor(Math.random() * 5) + 1,
    price: (Math.random() * 5000 + 100).toFixed(2),
  }), Math.floor(Math.random() * 3) + 1),
  remark: Math.random() > 0.5 ? '请尽快发货' : '',
  deliveryAddress: '广东省深圳市南山区科技园',
}), 35)

// Mock: 客户数据
const mockCustomers = mockList((i) => ({
  id: 2000 + i,
  name: ['张伟', '李娜', '王磊', '赵敏', '陈静'][i % 5],
  phone: `1390000${String(i).padStart(4, '0')}`,
  email: `customer${i}@example.com`,
  company: ['科技有限公司', '网络公司', '集团', '电子有限公司'][i % 4],
  totalOrders: Math.floor(Math.random() * 50) + 1,
  totalAmount: (Math.random() * 100000 + 1000).toFixed(2),
  createdAt: now.subtract(i * 10, 'day').format('YYYY-MM-DD HH:mm:ss'),
  address: '广东省深圳市福田区',
}), 28)

// Mock: 库存数据
const mockInventory = mockList((i) => ({
  id: 3000 + i,
  productNo: `PROD${String(8001 + i)}`,
  name: [
    'iPhone 15 Pro Max', 'AirPods Pro 2', 'MacBook Pro 16"',
    'iPad Air M2', 'Apple Watch Ultra', 'Mac Mini M2',
    'AirTag 4Pack', 'MagSafe 充电器', '妙控键盘',
    'Apple Pencil 2', 'Studio Display', 'HomePod mini',
  ][i % 12],
  category: ['电子产品', '配件', '电脑'][i % 3],
  price: (Math.random() * 10000 + 100).toFixed(2),
  stock: Math.floor(Math.random() * 200),
  safeStock: 20,
  soldCount: Math.floor(Math.random() * 500),
  unit: '件',
  updatedAt: now.subtract(i * 2, 'hour').format('YYYY-MM-DD HH:mm:ss'),
}), 20)

// Mock: 销售图表数据
function mockChartData(days = 7) {
  const dates = []
  const values = []
  for (let i = days - 1; i >= 0; i--) {
    dates.push(now.subtract(i, 'day').format('MM-DD'))
    values.push(Math.floor(Math.random() * 50000 + 5000))
  }
  return { dates, values }
}

const mockSalesReport = {
  totalRevenue: 1285600,
  totalOrders: 3542,
  avgOrderValue: 362.8,
  growthRate: 12.5,
  revenueChart: mockChartData(7),
  categoryChart: {
    names: ['电子产品', '配件', '电脑', '家居', '服饰'],
    values: [45000, 28000, 22000, 15000, 8000],
  },
  recentOrders: mockOrders.slice(0, 5),
}

// ══════════════════════════════════════════════
// API 方法
// ══════════════════════════════════════════════

/**
 * API 统一出口
 * @namespace api
 * @description 5 个业务模块 + 仪表盘，全部返回 Promise<ApiResponse<T>>
 *
 * 类型引用（JSDoc）：
 * - ApiResponse<T>, PageParams, PageResult<T> → @/types/common
 * - DashboardStats → @/types/dashboard
 * - Order, OrderForm → @/types/order
 * - Customer, CustomerForm → @/types/customer
 * - Stock, StockForm → @/types/stock
 * - SalesReport → @/types/report
 * - SystemSettings, SettingsForm → @/types/setting
 */
export const api = {
  // ═══ 仪表盘 ═══
  /**
   * 获取仪表盘统计数据
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/dashboard').DashboardStats>>}
   */
  getDashboardStats() {
    return Promise.resolve({ code: 200, data: mockDashboardStats })
  },

  /**
   * 获取仪表盘趋势图数据（近7天）
   * @returns {Promise<import('@/types/common').ApiResponse<{ dates: string[], revenue: number[], orders: number[] }>>}
   */
  getDashboardTrend() {
    const dates = []
    const revenue = []
    const orders = []
    for (let i = 6; i >= 0; i--) {
      dates.push(now.subtract(i, 'day').format('MM-DD'))
      revenue.push(Math.floor(Math.random() * 50000 + 8000))
      orders.push(Math.floor(Math.random() * 60 + 30))
    }
    return Promise.resolve({ code: 200, data: { dates, revenue, orders } })
  },

  /**
   * 获取品类分布饼图数据
   * @returns {Promise<import('@/types/common').ApiResponse<{ names: string[], values: number[] }>>}
   */
  getCategoryDistribution() {
    return Promise.resolve({
      code: 200,
      data: {
        names: ['电子产品', '电脑办公', '手机配件', '智能穿戴', '家居生活'],
        values: [420, 280, 210, 155, 98],
      },
    })
  },

  // ═══ 订单 ═══
  /**
   * 获取订单列表（分页+搜索）
   * @param {import('@/types/common').PageParams} [params]
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/common').PageResult<import('@/types/order').Order>>>}
   */
  getOrders(params = {}) {
    let list = [...mockOrders]
    const { page = 1, size = 10, keyword = '', status = '' } = params

    if (keyword) {
      list = list.filter(
        (o) =>
          o.orderNo.includes(keyword) ||
          o.customerName.includes(keyword) ||
          o.phone.includes(keyword)
      )
    }
    if (status) {
      list = list.filter((o) => o.status === status)
    }

    const total = list.length
    const start = (page - 1) * size
    const pageList = list.slice(start, start + size)

    return Promise.resolve({
      code: 200,
      data: {
        list: pageList,
        page,
        size,
        total,
        totalPages: Math.ceil(total / size),
      },
    })
  },

  /**
   * 获取单个订单详情
   * @param {number} id - 订单ID
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/order').Order>>}
   */
  getOrder(id) {
    const order = mockOrders.find((o) => o.id === Number(id)) || mockOrders[0]
    return Promise.resolve({ code: 200, data: order })
  },

  /**
   * 创建订单
   * @param {import('@/types/order').OrderForm} data - 订单表单
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/order').Order>>}
   */
  createOrder(data) {
    return Promise.resolve({ code: 200, msg: '创建成功', data: { id: Date.now(), ...data } })
  },

  /**
   * 更新订单
   * @param {number} id - 订单ID
   * @param {import('@/types/order').OrderForm} data - 订单表单
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  updateOrder(id, data) {
    return Promise.resolve({ code: 200, msg: '修改成功', data: { id, ...data } })
  },

  /**
   * 删除订单
   * @param {number} id - 订单ID
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  deleteOrder(id) {
    return Promise.resolve({ code: 200, msg: '删除成功' })
  },

  // ═══ 客户 ═══
  /**
   * 获取客户列表（分页+搜索）
   * @param {import('@/types/common').PageParams} [params]
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/common').PageResult<import('@/types/customer').Customer>>>}
   */
  getCustomers(params = {}) {
    let list = [...mockCustomers]
    const { page = 1, size = 10, keyword = '' } = params

    if (keyword) {
      list = list.filter(
        (c) => c.name.includes(keyword) || c.phone.includes(keyword)
      )
    }

    const total = list.length
    const start = (page - 1) * size
    return Promise.resolve({
      code: 200,
      data: {
        list: list.slice(start, start + size),
        page,
        size,
        total,
        totalPages: Math.ceil(total / size),
      },
    })
  },

  /**
   * 添加客户
   * @param {import('@/types/customer').CustomerForm} data - 客户表单
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/customer').Customer>>}
   */
  createCustomer(data) {
    return Promise.resolve({ code: 200, msg: '添加成功', data: { id: Date.now(), ...data } })
  },

  /**
   * 更新客户
   * @param {number} id - 客户ID
   * @param {import('@/types/customer').CustomerForm} data - 客户表单
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  updateCustomer(id, data) {
    return Promise.resolve({ code: 200, msg: '修改成功' })
  },

  /**
   * 删除客户
   * @param {number} id - 客户ID
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  deleteCustomer(id) {
    return Promise.resolve({ code: 200, msg: '删除成功' })
  },

  // ═══ 库存 ═══
  /**
   * 获取库存列表（分页+搜索+分类筛选）
   * @param {import('@/types/common').PageParams} [params]
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/common').PageResult<import('@/types/stock').Stock>>>}
   */
  getStocks(params = {}) {
    let list = [...mockInventory]
    const { page = 1, size = 10, keyword = '', category = '' } = params

    if (keyword) {
      list = list.filter((item) => item.name.includes(keyword) || item.productNo.includes(keyword))
    }
    if (category) {
      list = list.filter((item) => item.category === category)
    }

    // 转换字段名以匹配 StockList.vue 期望的格式
    const mappedList = list.map((item) => ({
      ...item,
      productName: item.name,
      sku: item.productNo,
      currentStock: item.stock,
      safeStock: item.safeStock,
      stockLevel: item.stock <= 10 ? 'critical' : item.stock <= 30 ? 'low' : item.stock <= 60 ? 'normal' : 'sufficient',
      lastInTime: item.updatedAt,
      lastOutTime: item.updatedAt,
    }))

    const total = mappedList.length
    const start = (page - 1) * size
    return Promise.resolve({
      code: 200,
      data: {
        list: mappedList.slice(start, start + size),
        page,
        size,
        total,
        totalPages: Math.ceil(total / size),
      },
    })
  },

  /**
   * 更新库存
   * @param {number} id - 商品ID
   * @param {import('@/types/stock').StockForm} data - 库存表单
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  updateStock(id, data) {
    return Promise.resolve({ code: 200, msg: '更新成功' })
  },

  // ═══ 销售报表 ═══
  /**
   * 获取销售报表
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/report').SalesReport>>}
   */
  getSalesReport() {
    return Promise.resolve({ code: 200, data: mockSalesReport })
  },

  // ═══ 系统设置 ═══
  /**
   * 获取系统设置
   * @returns {Promise<import('@/types/common').ApiResponse<import('@/types/setting').SystemSettings>>}
   */
  getSystemSettings() {
    return Promise.resolve({
      code: 200,
      data: {
        siteName: 'OrderSys 订单管理系统',
        logo: '',
        contactPhone: '400-888-8888',
        contactEmail: 'admin@ordersys.com',
        orderAutoConfirmHours: 48,
        lowStockAlert: true,
        lowStockThreshold: 20,
        smsNotify: true,
        emailNotify: false,
        maintenanceMode: false,
      },
    })
  },

  /**
   * 更新系统设置
   * @param {import('@/types/setting').SettingsForm} data - 设置表单
   * @returns {Promise<import('@/types/common').ApiResponse<null>>}
   */
  updateSystemSettings(data) {
    return Promise.resolve({ code: 200, msg: '保存成功' })
  },
}

export default http