<script setup>
import { useAppStore } from '@/stores/app'

const appStore = useAppStore()
const route = useRoute()
const router = useRouter()

// 需要缓存的列表页名称（来自路由 meta.keepAlive）
const keepAliveNames = computed(() => {
  const names = []
  router.options.routes.forEach((r) => {
    if (r.children) {
      r.children.forEach((child) => {
        if (child.meta?.keepAlive && child.name) names.push(child.name)
      })
    }
  })
  return names
})

// 侧边栏菜单（只显示非隐藏项）
const menuItems = computed(() => {
  const items = []
  router.options.routes.forEach((r) => {
    if (r.children) {
      r.children.forEach((child) => {
        if (!child.meta?.hidden) {
          items.push({
            path: `/${child.path}`,
            title: child.meta?.title || '',
            icon: child.meta?.icon || 'Menu',
          })
        }
      })
    }
  })
  return items
})

const activeMenu = computed(() => {
  const p = route.path
  if (p.startsWith('/orders')) return '/orders'
  return p
})

// 通知列表（模拟数据）
const notifications = ref([
  { id: 1, title: '新订单提醒', content: '订单 ORD20240507 已创建', time: '10分钟前', read: false },
  { id: 2, title: '库存预警', content: 'AirPods Pro 2 库存不足', time: '30分钟前', read: false },
  { id: 3, title: '系统通知', content: '系统已更新至 v2.1.0', time: '1小时前', read: false },
])
const unreadCount = computed(() => notifications.value.filter((n) => !n.read).length)

function onMenuSelect(index) {
  router.push(index)
}

function onNotificationsClick() {
  // 标记全部已读
  notifications.value.forEach((n) => (n.read = true))
}

function onLogout() {
  ElMessageBox.confirm('确定要退出登录吗？', '退出确认', {
    confirmButtonText: '确定退出',
    cancelButtonText: '取消',
    type: 'warning',
  })
    .then(() => {
      ElMessage.success('已退出登录')
      router.push('/dashboard')
    })
    .catch(() => {})
}

function onDropdownCommand(command) {
  if (command === 'profile') {
    ElMessage.info('个人中心（演示功能）')
  } else if (command === 'settings') {
    router.push('/settings')
  } else if (command === 'logout') {
    onLogout()
  }
}
</script>

<template>
  <el-container class="main-layout">
    <!-- ═══ 侧边栏 ═══ -->
    <el-aside :width="appStore.sidebarWidth" class="sidebar">
      <div class="sidebar-header">
        <span v-if="!appStore.sidebarCollapsed" class="sidebar-logo">
          <el-icon :size="22"><TrendCharts /></el-icon>
          <span class="sidebar-title">OrderSys</span>
        </span>
        <span v-else class="sidebar-logo--collapsed">
          <el-icon :size="22"><TrendCharts /></el-icon>
        </span>
      </div>

      <el-menu
        :default-active="activeMenu"
        :collapse="appStore.sidebarCollapsed"
        :collapse-transition="false"
        background-color="transparent"
        text-color="var(--sidebar-text)"
        active-text-color="var(--color-primary-light)"
        class="sidebar-menu"
        @select="onMenuSelect"
      >
        <el-menu-item v-for="item in menuItems" :key="item.path" :index="item.path">
          <el-icon :size="18">
            <component :is="item.icon" />
          </el-icon>
          <template #title>{{ item.title }}</template>
        </el-menu-item>
      </el-menu>

      <div class="sidebar-footer">
        <el-button
          text
          class="collapse-btn"
          @click="appStore.toggleSidebar()"
        >
          <el-icon :size="18">
            <Fold v-if="!appStore.sidebarCollapsed" />
            <Expand v-else />
          </el-icon>
        </el-button>
      </div>
    </el-aside>

    <!-- ═══ 右侧内容区 ═══ -->
    <el-container>
      <!-- 顶栏 -->
      <el-header class="top-header">
        <div class="header-left">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item :to="{ path: '/dashboard' }">
              <el-icon :size="14"><HomeFilled /></el-icon>
              首页
            </el-breadcrumb-item>
            <el-breadcrumb-item v-if="route.meta.title && route.path !== '/dashboard'">
              {{ route.meta.title }}
            </el-breadcrumb-item>
          </el-breadcrumb>
        </div>

        <div class="header-right">
          <el-popover
            placement="bottom-end"
            :width="300"
            trigger="click"
          >
            <template #reference>
              <el-badge :value="unreadCount" :max="99" :hidden="unreadCount === 0" class="header-badge">
                <el-button text circle @click="onNotificationsClick">
                  <el-icon :size="20"><Bell /></el-icon>
                </el-button>
              </el-badge>
            </template>
            <div class="notify-list">
              <h4 style="margin: 0 0 12px; font-size: 15px;">消息通知</h4>
              <div
                v-for="item in notifications"
                :key="item.id"
                class="notify-item"
              >
                <div class="notify-dot" :class="{ unread: !item.read }" />
                <div class="notify-body">
                  <div class="notify-title">{{ item.title }}</div>
                  <div class="notify-content">{{ item.content }}</div>
                  <div class="notify-time">{{ item.time }}</div>
                </div>
              </div>
            </div>
          </el-popover>

          <el-dropdown trigger="click" @command="onDropdownCommand">
            <span class="user-avatar">
              <el-avatar :size="32" icon="UserFilled" />
              <span class="user-name">管理员</span>
              <el-icon :size="14"><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">
                  <el-icon><User /></el-icon>
                  个人中心
                </el-dropdown-item>
                <el-dropdown-item command="settings">
                  <el-icon><Setting /></el-icon>
                  系统设置
                </el-dropdown-item>
                <el-dropdown-item command="logout" divided>
                  <el-icon><SwitchButton /></el-icon>
                  退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>

      <!-- 主内容区（keep-alive 缓存 + 过渡动画）-->
      <el-main class="main-content">
        <router-view v-slot="{ Component }">
          <transition name="page-fade" mode="out-in">
            <keep-alive :include="keepAliveNames">
              <component :is="Component" />
            </keep-alive>
          </transition>
        </router-view>
      </el-main>
    </el-container>
  </el-container>
</template>

<style scoped>
.main-layout {
  height: 100vh;
  overflow: hidden;
}

/* ═══ 侧边栏 ═══ */
.sidebar {
  background: var(--sidebar-bg);
  display: flex;
  flex-direction: column;
  transition: width var(--transition-slow);
  overflow: hidden;
}

.sidebar-header {
  height: var(--header-height);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  color: var(--color-primary-light);
  padding: 0 var(--spacing-lg);
}

.sidebar-logo--collapsed {
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--color-primary-light);
}

.sidebar-title {
  font-size: var(--font-size-lg);
  font-weight: 700;
  letter-spacing: -0.025em;
}

.sidebar-menu {
  flex: 1;
  padding: var(--spacing-sm) 0;
}

.sidebar-menu .el-menu-item {
  height: 44px;
  line-height: 44px;
  margin: 2px 8px;
  border-radius: var(--radius-base);
  font-size: var(--font-size-base);
}

.sidebar-menu .el-menu-item:hover {
  background: var(--sidebar-item-hover) !important;
  color: var(--sidebar-text-active) !important;
}

.sidebar-menu .el-menu-item.is-active {
  background: var(--sidebar-item-active) !important;
  color: var(--color-primary-light) !important;
}

.sidebar-footer {
  height: 52px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
}

.collapse-btn {
  color: var(--sidebar-text) !important;
  width: 100%;
  height: 100%;
}

.collapse-btn:hover {
  color: var(--sidebar-text-active) !important;
}

/* ═══ 顶栏 ═══ */
.top-header {
  height: var(--header-height);
  background: var(--header-bg);
  border-bottom: 1px solid var(--header-border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 var(--spacing-xl);
  flex-shrink: 0;
}

.header-left {
  display: flex;
  align-items: center;
}

.header-right {
  display: flex;
  align-items: center;
  gap: var(--spacing-base);
}

.header-badge {
  display: flex;
  align-items: center;
}

.user-avatar {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  cursor: pointer;
  color: var(--color-text-secondary);
  padding: var(--spacing-xs) var(--spacing-sm);
  border-radius: var(--radius-base);
  transition: background var(--transition-fast);
}

.user-avatar:hover {
  background: var(--color-bg);
}

.user-name {
  font-size: var(--font-size-sm);
  font-weight: 500;
}

/* ═══ 主内容区 ═══ */
.main-content {
  padding: 0;
  background: var(--color-bg);
  overflow-y: auto;
  position: relative;
}

/* ═══ 挤压式页面过渡动画（南孚电池风格） ═══ */
/* 新页面：先水平挤压（窄→宽）+ 下方位移回弹 */
.page-fade-enter-active {
  transition: all 0.45s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.page-fade-enter-from {
  opacity: 0;
  transform: scaleX(0.92) scaleY(0.94) translateY(16px);
  filter: blur(2px);
}

/* 旧页面：横向挤压收缩淡出 */
.page-fade-leave-active {
  transition: all 0.3s cubic-bezier(0.36, 0, 0.66, -0.56);
  position: absolute;
}

.page-fade-leave-to {
  opacity: 0;
  transform: scaleX(0.88) scaleY(0.9);
  filter: blur(4px);
}

/* ═══ 通知弹窗 ═══ */
.notify-list {
  max-height: 280px;
  overflow-y: auto;
}

.notify-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 0;
  border-bottom: 1px solid var(--color-border);
}

.notify-item:last-child {
  border-bottom: none;
}

.notify-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--color-text-tertiary);
  margin-top: 6px;
  flex-shrink: 0;
}

.notify-dot.unread {
  background: var(--color-primary);
}

.notify-body {
  flex: 1;
  min-width: 0;
}

.notify-title {
  font-size: 13px;
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: 2px;
}

.notify-content {
  font-size: 12px;
  color: var(--color-text-secondary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.notify-time {
  font-size: 11px;
  color: var(--color-text-tertiary);
  margin-top: 4px;
}

/* ═══ 响应式 ═══ */
@media (max-width: 768px) {
  .sidebar {
    position: fixed;
    z-index: 100;
    height: 100vh;
  }

  .user-name {
    display: none;
  }
}
</style>