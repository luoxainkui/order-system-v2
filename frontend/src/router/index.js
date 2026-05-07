import { createRouter, createWebHistory } from 'vue-router'

/**
 * 路由配置 - 路由层
 * 8 个核心页面，全部懒加载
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
        meta: { title: '仪表盘', icon: 'Odometer' },
      },
      {
        path: 'orders',
        name: 'OrderList',
        component: () => import('@/views/orders/OrderList.vue'),
        meta: { title: '订单管理', icon: 'Document' },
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
        meta: { title: '客户管理', icon: 'User' },
      },
      {
        path: 'inventory',
        name: 'InventoryList',
        component: () => import('@/views/inventory/StockList.vue'),
        meta: { title: '库存管控', icon: 'Box' },
      },
      {
        path: 'reports',
        name: 'SalesReport',
        component: () => import('@/views/reports/SalesReport.vue'),
        meta: { title: '销售报表', icon: 'TrendCharts' },
      },
      {
        path: 'settings',
        name: 'SystemSettings',
        component: () => import('@/views/settings/SystemSettings.vue'),
        meta: { title: '系统设置', icon: 'Setting' },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

export default router