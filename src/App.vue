<script setup lang="ts">
import { ref, computed } from "vue";
import SonglistEditor from './pages/songlist-editor/SonglistEditor.vue';
import ChartConstantQuery from './pages/chart-constant/ChartConstantQuery.vue';

// 类型定义
interface MenuItem {
  id: string;
  label: string;
  icon: string;
  color: string;
  children?: MenuItem[];
}

// 响应式状态
const isMenuOpen = ref(false);
const activeItem = ref("home");
const expandedMenu = ref<string | null>(null); // 用于控制子菜单展开状态

// 菜单数据
const menuItems: MenuItem[] = [
  { id: 'home', label: '首页', icon: 'fa-home', color: '#6366f1' },
  { id: 'settings', label: '设置', icon: 'fa-gear', color: '#ef4444' },
  { 
    id: 'arcaea', 
    label: 'Arcaea', 
    icon: 'fa-music',
    color: '#ec4899',
    children: [
      { id: 'arcaea-home', label: '定数表', icon: 'fa-chart-line', color: '#10b981' },
      { id: 'arcaea-songs', label: 'Songlist生成器', icon: 'fa-list-check', color: '#f59e0b' },
      { id: 'arcaea-settings', label: 'STEP计算', icon: 'fa-calculator', color: '#3b82f6' }
    ]
  },
  { id: 'about', label: '关于', icon: 'fa-circle-info', color: '#8b5cf6' }
];

// 切换菜单显示/隐藏
const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value;
  if (!isMenuOpen.value) {
    expandedMenu.value = null; // 关闭菜单时收起所有子菜单
  }
};

// 切换子菜单展开/折叠
const toggleSubMenu = (menuId: string) => {
  expandedMenu.value = expandedMenu.value === menuId ? null : menuId;
};

// 处理菜单项点击
const handleMenuClick = (itemId: string) => {
  activeItem.value = itemId;
  isMenuOpen.value = false;
};

// 检查菜单项是否为当前活动项
const isActive = (itemId: string) => {
  return activeItem.value === itemId;
};

// 检查是否有子菜单是活动项
const hasActiveChild = (menu: MenuItem) => {
  return menu.children?.some(child => isActive(child.id)) || false;
};

// 计算当前活动页标题
const activeTitle = computed(() => {
  const activeMenuItem = menuItems.find(item => 
    isActive(item.id) || (item.children && item.children.some(child => isActive(child.id)))
  );
  
  if (activeMenuItem?.children) {
    const activeChild = activeMenuItem.children.find(child => isActive(child.id));
    return activeChild?.label || 'Music Game Toolbox';
  }
  
  return menuItems.find(item => isActive(item.id))?.label || 'MusicGameToolbox';
});
</script>

<template>
  <div class="app-container">
    <!-- 顶部导航栏 -->
    <header class="top-nav">
      <button class="menu-toggle" @click="toggleMenu">
        <i class="fas fa-bars"></i>
      </button>
      <h1>{{ activeTitle }}</h1>
    </header>
    
    <!-- 主内容区 -->
    <main class="main-content">
      
      <div class="content-body">
        <Transition name="fade-slide" mode="out-in">
          <div :key="activeItem">
            <div v-if="activeItem === 'home'">
              <div class="row">
                <a href="https://vitejs.dev" target="_blank">
                  <img src="/vite.svg" class="logo vite" alt="Vite logo" />
                </a>
                <a href="https://tauri.app" target="_blank">
                  <img src="/tauri.svg" class="logo tauri" alt="Tauri logo" />
                </a>
                <a href="https://vuejs.org/" target="_blank">
                  <img src="/vite.svg" class="logo vue" alt="Vue logo" />
                </a>
              </div>
              <p>Click on the Tauri, Vite, and Vue logos to learn more.</p>
            </div>
            
            <div v-else-if="activeItem === 'settings'">
              <h2>设置</h2>
              <p>这里是设置页面</p>
            </div>
            
            <div v-else-if="activeItem === 'about'">
              <h2>关于</h2>
              <p>这是一个基于 Tauri + Vue 3 开发的音乐游戏工具箱</p>
            </div>
            
            <!-- Arcaea子菜单页面 -->
            <div v-else-if="activeItem === 'arcaea-home'">
              <ChartConstantQuery />
            </div>
            
            <div v-else-if="activeItem === 'arcaea-songs'">
              <SonglistEditor />
            </div>
            
            <div v-else-if="activeItem === 'arcaea-settings'">
              <h2>Arcaea设置</h2>
              <p>这里可以配置Arcaea相关的设置选项。</p>
            </div>
          </div>
        </Transition>
      </div>
    </main>
    
    <!-- 全屏菜单 -->
    <Transition name="menu-fade">
      <div v-if="isMenuOpen" class="metro-menu-overlay" @click="toggleMenu"></div>
    </Transition>
    <Transition name="menu-slide">
      <div v-if="isMenuOpen" class="metro-menu">
        <div class="metro-menu-header">
          <h2>Music Game Toolbox</h2>
          <div class="menu-actions">
            <button class="menu-close" @click="toggleMenu">
              <i class="fas fa-times"></i>
            </button>
          </div>
        </div>
        <!-- 列表式菜单 -->
        <div class="menu-list">
          <!-- 一级菜单项 -->
          <div 
            v-for="item in menuItems" 
            :key="item.id" 
            class="menu-item-container"
          >
            <!-- 一级菜单按钮 -->
            <div 
              class="menu-item"
              :class="{ 'menu-item-active': isActive(item.id) || hasActiveChild(item) }"
              :style="{ backgroundColor: item.color }"
              @click="item.children ? toggleSubMenu(item.id) : handleMenuClick(item.id)"
            >
              <div class="menu-item-content">
                <i :class="['fas', item.icon]"></i>
                <span>{{ item.label }}</span>
              </div>
              <!-- 子菜单展开指示器 -->
              <i 
                v-if="item.children" 
                class="fas" 
                :class="expandedMenu === item.id ? 'fa-chevron-down' : 'fa-chevron-right'"
              ></i>
            </div>
            
            <!-- 子菜单 -->
            <div 
              v-if="item.children && expandedMenu === item.id" 
              class="submenu"
            >
              <div 
                v-for="child in item.children" 
                :key="child.id"
                class="submenu-item"
                :class="{ 'submenu-item-active': isActive(child.id) }"
                :style="{ backgroundColor: child.color }"
                @click="handleMenuClick(child.id)"
              >
                <i :class="['fas', child.icon]"></i>
                <span>{{ child.label }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.app-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  width: 100%;
  overflow: hidden;
  position: relative;
  /* 刘海屏安全区域适配 */
  padding-top: env(safe-area-inset-top, 0px);
  padding-left: env(safe-area-inset-left, 0px);
  padding-right: env(safe-area-inset-right, 0px);
  box-sizing: border-box;
}

/* 顶部导航栏 */
.top-nav {
  display: flex;
  align-items: center;
  padding: 0 1.5rem;
  background-color: white;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  z-index: 10;
  height: 60px;
  /* 刘海屏安全区域适配 */
  padding-top: env(safe-area-inset-top, 0px);
  box-sizing: border-box;
}

.menu-toggle {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: var(--primary-color);
  margin-right: 1rem;
  padding: 0.5rem;
  border-radius: 4px;
  transition: all 0.25s ease;
  z-index: 11;
  position: relative;
}

.menu-toggle:hover {
  background-color: rgba(99, 102, 241, 0.1);
  transform: scale(1.1);
}

.top-nav h1 {
  margin: 0;
  font-size: 1.8rem;
  font-weight: 600;
  color: var(--text-color);
  transition: all 0.3s ease;
}

/* 主内容区样式 */
.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: auto;
  background-color: var(--bg-color, #f6f6f6);
  color: var(--text-color, #0f0f0f);
  z-index: 1;
}

.content-body {
  flex: 1;
  padding: 2rem;
  overflow: auto;
}

/* Metro菜单样式 */
.metro-menu-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  z-index: 100;
}

.metro-menu {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: #f6f6f6;
  z-index: 101;
  display: flex;
  flex-direction: column;
  overflow: auto;
  color: #0f0f0f;
  /* 刘海屏安全区域适配 */
  padding-top: env(safe-area-inset-top, 0px);
  padding-left: env(safe-area-inset-left, 0px);
  padding-right: env(safe-area-inset-right, 0px);
  box-sizing: border-box;
}

/* 菜单过渡动画 */
.menu-fade-enter-active,
.menu-fade-leave-active {
  transition: opacity 0.3s ease;
}

.menu-fade-enter-from,
.menu-fade-leave-to {
  opacity: 0;
}

.menu-slide-enter-active,
.menu-slide-leave-active {
  transition: transform 0.3s ease;
}

.menu-slide-enter-from {
  transform: translateY(100%);
}

.menu-slide-leave-to {
  transform: translateY(100%);
}

.metro-menu-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 2rem;
  background-color: white;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 102;
  /* 刘海屏安全区域适配 */
  padding-top: calc(1rem + env(safe-area-inset-top, 0px));
  box-sizing: border-box;
}

.metro-menu-header h2 {
  margin: 0;
  font-size: 1.5rem;
  font-weight: 600;
}

.menu-actions {
  display: flex;
  gap: 1rem;
}

.menu-close {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: var(--error-color);
  padding: 0.5rem;
  border-radius: 4px;
  transition: all 0.25s ease;
}

.menu-close:hover {
  background-color: rgba(239, 68, 68, 0.1);
  transform: scale(1.1);
}

/* 列表式菜单样式 */
.menu-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  padding: 1.5rem;
  max-width: 400px;
  margin: 0 auto;
  width: 100%;
  box-sizing: border-box;
}

/* 菜单项容器 */
.menu-item-container {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

/* 一级菜单项 */
.menu-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 1.5rem;
  color: white;
  cursor: pointer;
  transition: all 0.3s ease;
  border-radius: 8px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.menu-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}

.menu-item-active {
  box-shadow: 0 6px 15px rgba(0, 0, 0, 0.2);
}

.menu-item-content {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.menu-item i {
  font-size: 1.5rem;
}

.menu-item span {
  font-size: 1.2rem;
  font-weight: 600;
}

/* 子菜单样式 */
.submenu {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  padding-left: 1rem;
}

/* 子菜单项 */
.submenu-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.8rem 1.2rem;
  color: white;
  cursor: pointer;
  transition: all 0.3s ease;
  border-radius: 6px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.submenu-item:hover {
  transform: translateX(5px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
}

.submenu-item-active {
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
  transform: translateX(3px);
}

.submenu-item i {
  font-size: 1.2rem;
}

.submenu-item span {
  font-size: 1rem;
  font-weight: 500;
}

/* 动画效果 */
@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes slideUp {
  from {
    transform: translateY(100%);
  }
  to {
    transform: translateY(0);
  }
}

/* 深色模式适配 */
@media (prefers-color-scheme: dark) {
  .top-nav {
    background-color: #3d3d3d;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  }
  
  .content-header {
    background-color: #3d3d3d;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  }
  
  .metro-menu {
    background-color: var(--bg-color, #2f2f2f);
  }
  
  .metro-menu-header {
    background-color: #3d3d3d;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .top-nav {
    padding: 0 1rem;
  }
  
  .top-nav h1 {
    font-size: 1.2rem;
  }
  
  .metro-tiles {
    grid-template-columns: 1fr;
    padding: 1rem;
  }
  
  .metro-tile-subgroup {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .content-body {
    padding: 1rem;
  }
  
  /* 菜单响应式样式 */
  .menu-list {
    padding: 1rem;
    max-width: 100%;
    width: 100%;
  }
  
  .menu-item {
    padding: 0.8rem 1.2rem;
    border-radius: 6px;
  }
  
  .menu-item-content {
    gap: 0.8rem;
  }
  
  .menu-item i {
    font-size: 1.2rem;
  }
  
  .menu-item span {
    font-size: 1rem;
  }
  
  .submenu {
    padding-left: 0.5rem;
  }
  
  .submenu-item {
    padding: 0.6rem 1rem;
  }
  
  .submenu-item i {
    font-size: 1rem;
  }
  
  .submenu-item span {
    font-size: 0.9rem;
  }
}

/* 页面切换动画样式 */
.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.3s ease;
}

.fade-slide-enter-from {
  opacity: 0;
  transform: translateY(20px);
}

.fade-slide-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}
</style>

<style>
:root {
  font-family: Inter, Avenir, Helvetica, Arial, sans-serif;
  font-size: 16px;
  line-height: 24px;
  font-weight: 400;

  /* 基础颜色 */
  --text-color: #0f0f0f;
  --bg-color: #f6f6f6;
  
  /* 主题色 */
  --primary-color: #6366f1; /* 主色调 - 靛蓝 */
  --primary-hover: #4f46e5;
  --secondary-color: #ec4899; /* 次要色调 - 粉色 */
  --accent-color: #10b981; /* 强调色 - 绿色 */
  
  /* 功能色 */
  --success-color: #10b981;
  --warning-color: #f59e0b;
  --error-color: #ef4444;
  --info-color: #3b82f6;
  
  /* 边框和阴影 */
  --border-color: #e0e0e0;
  --shadow-sm: 0 2px 2px rgba(0, 0, 0, 0.1);
  --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);

  font-synthesis: none;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  -webkit-text-size-adjust: 100%;
}

body {
  margin: 0;
  padding: 0;
  overflow: hidden;
}

h2 {
  color: white;
}

/* 复用原有样式 */
.logo {
  height: 6em;
  padding: 1.5em;
  will-change: filter;
  transition: 0.75s;
}

.logo.tauri:hover {
  filter: drop-shadow(0 0 2em var(--primary-color));
}

.logo.vite:hover {
  filter: drop-shadow(0 0 2em var(--secondary-color));
}

.logo.vue:hover {
  filter: drop-shadow(0 0 2em var(--accent-color));
}

.row {
  display: flex;
  justify-content: center;
  margin-bottom: 1.5rem;
}

@media (prefers-color-scheme: dark) {
  :root {
    --text-color: #f6f6f6;
    --bg-color: #2f2f2f;
    
    /* 深色模式主题色 */
    --primary-color: #818cf8;
    --primary-hover: #6366f1;
    --secondary-color: #f472b6;
    --accent-color: #34d399;
    
    --success-color: #34d399;
    --warning-color: #fbbf24;
    --error-color: #f87171;
    --info-color: #60a5fa;
    
    --border-color: #444444;
    --shadow-sm: 0 2px 2px rgba(0, 0, 0, 0.3);
    --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.3);
    --shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.3);
  }
}
</style>