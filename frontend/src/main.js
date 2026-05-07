import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import App from './App.vue'
import router from './router'

// 引入全局样式（设计令牌 + 工具类 + 主题覆盖）
import '@/styles/variables.css'
import '@/styles/global.css'

const app = createApp(App)

// Pinia 状态管理
app.use(createPinia())

// Vue Router 路由
app.use(router)

// Element Plus UI 框架
app.use(ElementPlus)

// 注册所有 Element Plus 图标为全局组件
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

app.mount('#app')