import { createRouter, createWebHistory } from 'vue-router'
import NProgress from 'nprogress'
import 'nprogress/nprogress.css'

// NProgress 配置
NProgress.configure({ showSpinner: false, speed: 200, trickleSpeed: 100 })

/**
 * 路由配置 - 路由层
 * 8 个核心页面，全部懒加载
 * keepAlive 标记的页面会被缓存，返回时不重新挂载
 */
const routes = [
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '仪表盘', icon: 'Odometer', keepAlive: true },
      },
      {
        path: 'orders',
        name: 'OrderList',
        component: () => import('@/views/orders/OrderList.vue'),
        meta: { title: '订单管理', icon: 'Document', keepAlive: true },
      },
      {
        path: 'orders/create',
        name: 'OrderCreate',
        component: () => import('@/views/orders/OrderForm.vue'),
        meta: { title: '新增订单', icon: 'Plus', hidden: true },
      },
      {
        path: 'orders/:id/edit',
        name: 'OrderEdit',
        component: () => import('@/views/orders/OrderForm.vue'),
        meta: { title: '编辑订单', icon: 'Edit', hidden: true },
      },
      {
        path: 'orders/:id',
        name: 'OrderDetail',
        component: () => import('@/views/orders/OrderDetail.vue'),
        meta: { title: '订单详情', icon: 'View', hidden: true },
      },
      {
        path: 'customers',
        name: 'CustomerList',
        component: () => import('@/views/customers/CustomerList.vue'),
        meta: { title: '客户管理', icon: 'User', keepAlive: true },
      },
      {
        path: 'inventory',
        name: 'InventoryList',
        component: () => import('@/views/inventory/StockList.vue'),
        meta: { title: '库存管控', icon: 'Box', keepAlive: true },
      },
      {
        path: 'reports',
        name: 'SalesReport',
        component: () => import('@/views/reports/SalesReport.vue'),
        meta: { title: '销售报表', icon: 'TrendCharts', keepAlive: true },
      },
      {
        path: 'settings',
        name: 'SystemSettings',
        component: () => import('@/views/settings/SystemSettings.vue'),
        meta: { title: '系统设置', icon: 'Setting', keepAlive: true },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

// 全局路由守卫 — 页面加载进度条
router.beforeEach((to, from, next) => {
  if (from.name) NProgress.start()
  next()
})

router.afterEach(() => {
  NProgress.done()
})

export default router
