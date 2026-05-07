import { defineStore } from 'pinia'

/**
 * 全局应用状态管理 - 状态管理层
 * 侧边栏折叠、面包屑
 */
export const useAppStore = defineStore('app', () => {
  // ═══ 状态 ═══
  const sidebarCollapsed = ref(false)
  const breadcrumbs = ref([])

  // ═══ 计算属性 ═══
  const sidebarWidth = computed(() =>
    sidebarCollapsed.value ? '64px' : '220px'
  )

  // ═══ 方法 ═══
  function toggleSidebar() {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  function setBreadcrumbs(items) {
    breadcrumbs.value = items
  }

  return {
    sidebarCollapsed,
    breadcrumbs,
    sidebarWidth,
    toggleSidebar,
    setBreadcrumbs,
  }
})