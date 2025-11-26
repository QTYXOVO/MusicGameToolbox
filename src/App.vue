<script setup lang="ts">
import { ref } from "vue";
import SonglistEditor from './components/SonglistEditor.vue';

const isSidebarOpen = ref(false);
const activeItem = ref("home");

const toggleSidebar = () => {
  isSidebarOpen.value = !isSidebarOpen.value;
  // 当折叠主菜单时，同时折叠所有已展开的子菜单
  if (!isSidebarOpen.value) {
    expandedMenus.value = [];
  }
};

const menuItems = [
  { id: 'home', label: '首页', icon: 'fa-home' },
  { 
    id: 'greet', 
    label: 'Arcaea', 
    icon: 'fa-handshake',
    children: [
      { id: 'arcaea-home', label: 'Arcaea首页', icon: 'fa-gamepad' },
      { id: 'arcaea-songs', label: 'Songlist生成器', icon: 'fa-music' },
      { id: 'arcaea-settings', label: 'Arcaea设置', icon: 'fa-gear' }
    ]
  },
  { id: 'settings', label: '设置', icon: 'fa-gear' },
  { id: 'about', label: '关于', icon: 'fa-circle-info' }
];

const expandedMenus = ref<string[]>([]);

const toggleMenu = (menuId: string) => {
  const index = expandedMenus.value.indexOf(menuId);
  if (index > -1) {
    expandedMenus.value.splice(index, 1);
  } else {
    expandedMenus.value.push(menuId);
  }
};

const isMenuExpanded = (menuId: string) => {
  return expandedMenus.value.includes(menuId);
};

const handleMenuItemClick = (item: any) => {
  // 如果主菜单处于折叠状态且点击的是有子菜单的菜单项，同时展开主菜单和子菜单
  if (!isSidebarOpen.value && item.children) {
    toggleSidebar();
    toggleMenu(item.id); // 移除延迟，直接展开子菜单
  } else {
    // 正常处理点击事件
    item.children ? toggleMenu(item.id) : activeItem.value = item.id;
  }
};
</script>

<template>
  <div class="app-container">
    <aside :class="['sidebar', isSidebarOpen ? '' : 'sidebar-closed']">
      <header class="sidebar-header">
        <h2>菜单</h2>
        <button class="sidebar-toggle" @click="toggleSidebar">
          <i v-if="isSidebarOpen" class="fas fa-chevron-left"></i>
          <i v-else class="fas fa-chevron-right"></i>
        </button>
      </header>
      
      <nav class="sidebar-nav">
        <ul>
          <li v-for="item in menuItems" :key="item.id">
            <div 
              :class="['sidebar-item', { active: activeItem === item.id || (item.children && item.children.some(child => activeItem === child.id)) }]"
              @click="handleMenuItemClick(item)"
            >
              <i :class="['sidebar-icon', 'fas', item.icon]"></i>
              <span class="sidebar-text">{{ item.label }}</span>
              <i v-if="item.children" :class="['sidebar-submenu-toggle', 'fas', isMenuExpanded(item.id) ? 'fa-chevron-down' : 'fa-chevron-right']"></i>
            </div>
            
            <!-- 子菜单 -->
            <ul v-if="item.children" :class="['sidebar-submenu', { show: isMenuExpanded(item.id) }]">
              <li v-for="child in item.children" :key="child.id">
                <div 
                  :class="['sidebar-item', 'sidebar-subitem', { active: activeItem === child.id }]"
                  @click="activeItem = child.id"
                >
                  <i :class="['sidebar-icon', 'fas', child.icon]"></i>
                  <span class="sidebar-text">{{ child.label }}</span>
                </div>
              </li>
            </ul>
          </li>
        </ul>
      </nav>
    </aside>
    
    <!-- 主内容区 -->
    <main class="main-content">
      <div class="content-header">
        <h1>Welcome to Tauri + Vue</h1>
      </div>
      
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
                  <img src="./assets/vue.svg" class="logo vue" alt="Vue logo" />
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
              <h2>Arcaea首页</h2>
              <p>欢迎来到Arcaea工具箱，这里是Arcaea游戏相关功能的主页面。</p>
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
  </div>
</template>

<style scoped>
.app-container {
  display: flex;
  height: 100vh;
  width: 100%;
  overflow: hidden;
}

/* 侧边栏样式 */
.sidebar {
  width: 250px;
  background-color: #1e1e1e;
  color: white;
  display: flex;
  flex-direction: column;
  transition: width 0.3s ease;
  box-shadow: 2px 0 5px rgba(0, 0, 0, 0.1);
  z-index: 100;
  overflow: hidden;
}

.sidebar-closed {
  width: 70px;
}

.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.8rem;
  background-color: #2d2d2d;
  border-bottom: 1px solid #3d3d3d;
  position: relative;
}

.sidebar-header h2 {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 600;
  transition: opacity 0.3s ease, transform 0.3s ease, width 0.3s ease;
  opacity: 1;
  transform: translateX(0);
  white-space: nowrap;
  flex-shrink: 0;
}

.sidebar-closed .sidebar-header h2 {
  opacity: 0;
  transform: translateX(-10px);
  pointer-events: none;
  flex-shrink: 0;
  width: 0;
  margin: 0;
  position: absolute;
  left: 0.8rem;
}

.sidebar-toggle {
  background: none;
  border: none;
  color: white;
  font-size: 1.1rem;
  cursor: pointer;
  padding: 0.4rem;
  border-radius: 4px;
  transition: background-color 0.2s, transform 0.3s ease;
  min-width: 24px;
  text-align: center;
  position: relative;
  z-index: 1;
  transition-delay: 0s;
}

.sidebar-closed .sidebar-toggle {
  transform: translateX(-50%);
  left: 50%;
}

.sidebar-toggle:hover {
  background-color: #3d3d3d;
}

.sidebar-nav {
  flex: 1;
  padding: 1rem 0;
}

.sidebar-nav ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.sidebar-item {
  display: flex;
  align-items: center;
  padding: 0.8rem 1rem;
  cursor: pointer;
  transition: background-color 0.2s;
  border-left: 3px solid transparent;
  min-height: 40px;
  box-sizing: border-box;
}

.sidebar-item:hover {
  background-color: #2d2d2d;
}

.sidebar-item.active {
  background-color: #3d3d3d;
}

/* 父菜单项激活时显示主题色边框 */
.sidebar-item.active:not(.sidebar-subitem) {
  border-left-color: var(--primary-color);
  background-color: rgba(99, 102, 241, 0.1);
}

/* 子菜单项激活时显示次要主题色边框 */
.sidebar-subitem.active {
  border-left-color: var(--secondary-color);
  background-color: rgba(236, 72, 153, 0.1);
}

.sidebar-icon {
  font-size: 1.2rem;
  margin-right: 0.8rem;
  transition: margin-right 0.3s ease;
  min-width: 20px;
  text-align: center;
}

.sidebar-closed .sidebar-icon {
  margin-right: 0;
}

.sidebar-text {
  font-size: 0.9rem;
  transition: opacity 0.3s ease, transform 0.3s ease;
  opacity: 1;
  transform: translateX(0);
  white-space: nowrap;
  flex-shrink: 0;
}

.sidebar-submenu {
  list-style: none;
  padding: 0;
  margin: 0;
  background-color: #1a1a1a;
  padding-left: 1rem;
  max-height: 0;
  overflow: hidden;
  opacity: 0;
  transform: translateY(-10px);
  transition: all 0.3s ease;
}

.sidebar-submenu.show {
  max-height: 200px; /* 足够容纳子菜单的高度 */
  opacity: 1;
  transform: translateY(0);
}

.sidebar-subitem {
  padding-left: 2rem !important;
  font-size: 0.85rem;
}

.sidebar-submenu-toggle {
  margin-left: auto;
  font-size: 0.8rem;
  transition: transform 0.3s ease;
}

.sidebar-item {
  display: flex;
  align-items: center;
  padding: 0.8rem 1rem;
  cursor: pointer;
  transition: background-color 0.2s;
  border-left: 3px solid transparent;
  min-height: 40px;
  box-sizing: border-box;
  width: 100%;
}

.sidebar-closed .sidebar-text {
  opacity: 0;

  transform: translateX(-10px);
  pointer-events: none;
}

.sidebar-footer {
  padding: 1rem;
  background-color: #2d2d2d;
  border-top: 1px solid #3d3d3d;
  font-size: 0.8rem;
  color: #aaa;
  text-align: center;
}

/* 主内容区样式 */
.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: auto;
  background-color: var(--bg-color, #f6f6f6);
  color: var(--text-color, #0f0f0f);
}

.content-header {
  padding: 1.5rem;
  background-color: white;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.content-header h1 {
  margin: 0;
  font-size: 1.8rem;
  font-weight: 600;
}

.content-body {
  flex: 1;
  padding: 2rem;
  overflow: auto;
}

/* 深色模式适配 */
@media (prefers-color-scheme: dark) {
  .main-content {
    background-color: var(--bg-color, #2f2f2f);
    color: var(--text-color, #f6f6f6);
  }
  
  .content-header {
    background-color: #3d3d3d;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .sidebar {
    position: fixed;
    height: 100vh;
  }
  
  .sidebar-closed {
    transform: translateX(-100%);
  }
  
  .content-body {
    padding: 1rem;
  }
}

/* 菜单切换动画样式 */
.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.3s ease;
}

.fade-slide-enter-from {
  opacity: 0;
  transform: translateX(20px);
}

.fade-slide-leave-to {
  opacity: 0;
  transform: translateX(-20px);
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
  --sidebar-bg: #1e1e1e;
  --sidebar-hover: #2d2d2d;
  --sidebar-active: #3d3d3d;
  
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

a {
  font-weight: 500;
  color: #646cff;
  text-decoration: inherit;
}

a:hover {
  color: #535bf2;
}

input,
button {
  border-radius: 8px;
  border: 1px solid transparent;
  padding: 0.6em 1.2em;
  font-size: 1em;
  font-weight: 500;
  font-family: inherit;
  color: var(--text-color, #0f0f0f);
  background-color: white;
  transition: border-color 0.25s;
  box-shadow: 0 2px 2px rgba(0, 0, 0, 0.2);
}

button {
  cursor: pointer;
}

button {
  transition: all 0.25s ease;
}

button:hover {
  border-color: var(--primary-color);
  background-color: rgba(99, 102, 241, 0.1);
  transform: translateY(-1px);
  box-shadow: var(--shadow-md);
}

button:active {
  border-color: var(--primary-color);
  background-color: rgba(99, 102, 241, 0.2);
  transform: translateY(0);
  box-shadow: var(--shadow-sm);
}

input,
button {
  outline: none;
}

#greet-input {
  margin-right: 5px;
}

@media (prefers-color-scheme: dark) {
  :root {
    --text-color: #f6f6f6;
    --bg-color: #2f2f2f;
    --sidebar-bg: #1a1a1a;
    --sidebar-hover: #2a2a2a;
    --sidebar-active: #3a3a3a;
    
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

  a:hover {
    color: var(--primary-color);
  }

  input,
  button {
    color: #ffffff;
    background-color: #1f2937;
    border-color: var(--border-color);
  }
  button:hover {
    border-color: var(--primary-color);
  }
  button:active {
    background-color: #374151;
  }
}
</style>