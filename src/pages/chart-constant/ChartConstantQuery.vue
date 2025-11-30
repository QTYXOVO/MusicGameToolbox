<template>
  <div class="chart-constant-query">
    <!-- 标题 -->
    <h1 class="page-title">
      <i class="fas fa-chart-line title-icon"></i>
      Chart Constant 查询工具
    </h1>

    <!-- 搜索栏 -->
    <div class="search-container">
      <div class="search-box">
        <i class="fas fa-search search-icon"></i>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="搜索歌曲名称或曲师..."
          class="search-input"
          @focus="isSearchFocused = true"
          @blur="isSearchFocused = false"
        />
        <button
          v-if="searchQuery"
          class="clear-btn"
          @click="clearSearch"
          aria-label="清除搜索"
        >
          <i class="fas fa-times"></i>
        </button>
      </div>
      <div class="search-stats">
        <i class="fas fa-music"></i>
        共找到 {{ filteredSongs.length }} 首歌曲
      </div>
    </div>

    <!-- 歌曲列表 -->
    <div class="songs-list">
      <div
        v-for="(song, index) in filteredSongs"
        :key="index"
        class="song-list-item"
        :style="{ animationDelay: `${index % 10 * 50}ms` }"
      >
        <!-- 歌曲封面 -->
        <div class="song-list-item__image-wrapper">
          <img
            :src="getSongImage(song.id)"
            :alt="song.name"
            class="song-list-item__image"
            loading="lazy"
            @error="handleImageError($event)"
          />
        </div>

        <!-- 歌曲信息 -->
        <div class="song-list-item__content">
          <!-- 歌曲基本信息 -->
          <div class="song-list-item__header">
            <h3 class="song-list-item__name">{{ song.name }}</h3>
            <p class="song-list-item__artist">{{ song.artist }}</p>
          </div>
        </div>

        <!-- 难度定数 -->
        <div class="song-list-item__difficulties">
          <div
            v-for="(diff, diffIndex) in song.difficulties"
            :key="diffIndex"
            class="difficulty-tag"
            :class="`difficulty-tag--${diff.type}`"
          >
            <span class="difficulty-tag__value">{{ diff.constant || '-' }}</span>
            <div class="difficulty-tag__image"></div>
          </div>
        </div>
      </div>
    </div>

    <!-- 空状态 -->
    <div v-if="filteredSongs.length === 0 && !loading" class="empty-state">
      <div class="empty-state__content">
        <i class="fas fa-music empty-state__icon"></i>
        <h3 class="empty-state__title">没有找到匹配的歌曲</h3>
        <p class="empty-state__text">
          尝试调整搜索关键词，或检查是否有拼写错误
        </p>
        <button class="empty-state__button" @click="clearSearch">
          <i class="fas fa-refresh"></i>
          重置搜索
        </button>
      </div>
    </div>

    <!-- 加载状态 -->
    <div v-if="loading" class="loading-state">
      <div class="loading-state__content">
        <div class="loading-spinner"></div>
        <p class="loading-state__text">正在加载歌曲数据...</p>
        <div class="loading-dots">
          <span></span>
          <span></span>
          <span></span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import chartConstants from './ChartConstant.json';
import songsStructure from './SongsStructure.json';

// 类型定义
interface ChartConstant {
  constant: number;
}

interface SongInfo {
  name: string;
  artist: string;
}

interface Difficulty {
  type: string;
  constant: number | null;
}

interface Song {
  id: string;
  name: string;
  artist: string;
  difficulties: Difficulty[];
}

// 常量定义
const DIFFICULTY_TYPES = ['PST', 'PRS', 'FTR', 'BYD', 'ETR'] as const;
const DEFAULT_IMAGE = 'https://via.placeholder.com/300x300?text=No+Image';

// 响应式状态
const loading = ref(true);
const searchQuery = ref('');
const allSongs = ref<Song[]>([]);
const isSearchFocused = ref(false);



// 获取歌曲图片URL
const getSongImage = (songId: string): string => {
  return new URL(`./img/${songId}.jpg`, import.meta.url).href;
};

// 处理图片加载错误
const handleImageError = (event: Event) => {
  const target = event.target as HTMLImageElement;
  target.src = DEFAULT_IMAGE;
};

// 过滤歌曲列表
const filteredSongs = computed(() => {
  if (!searchQuery.value.trim()) {
    return allSongs.value;
  }
  
  const query = searchQuery.value.toLowerCase().trim();
  return allSongs.value.filter(song => 
    song.name.toLowerCase().includes(query) || 
    song.artist.toLowerCase().includes(query)
  );
});

// 清除搜索
const clearSearch = () => {
  searchQuery.value = '';
};

// 初始化歌曲数据
const initSongs = () => {
  try {
    const songs: Song[] = [];
    
    // 遍历所有歌曲ID
    for (const [songId, constants] of Object.entries(chartConstants as Record<string, ChartConstant[]>)) {
      // 获取歌曲基本信息
      // 移除version属性以修复类型问题
      const { version, ...songData } = songsStructure as any;
      const songInfo = (songData as Record<string, SongInfo[]>)[songId]?.[0];
      if (!songInfo) continue;
      
      // 处理难度定数 - 总是显示所有难度类型，即使没有值
      const difficulties: Difficulty[] = DIFFICULTY_TYPES.map((type, index) => {
        const diff = constants[index];
        return {
          type,
          constant: diff?.constant || null
        };
      });
      
      // 添加到歌曲列表
      songs.push({
        id: songId,
        name: songInfo.name,
        artist: songInfo.artist,
        difficulties
      });
    }
    
    allSongs.value = songs;
  } catch (error) {
    console.error('初始化歌曲数据失败:', error);
  } finally {
    loading.value = false;
  }
};

// 组件挂载时初始化数据
onMounted(() => {
  initSongs();
});
</script>

<style scoped>
/* 全局变量 */
:root {
  --primary-color: #6366f1;
  --secondary-color: #8b5cf6;
  --success-color: #10b981;
  --warning-color: #f59e0b;
  --danger-color: #ef4444;
  --bg-color: #f8fafc;
  --card-bg: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --text-muted: #94a3b8;
  --border-color: #e2e8f0;
  --shadow-sm: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.06);
  --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
  --shadow-hover: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* 深色模式 */
@media (prefers-color-scheme: dark) {
  :root {
    --bg-color: #0f172a;
    --card-bg: #1e293b;
    --text-primary: #f1f5f9;
    --text-secondary: #cbd5e1;
    --text-muted: #94a3b8;
    --border-color: #334155;
    --shadow-sm: 0 1px 3px 0 rgba(0, 0, 0, 0.3), 0 1px 2px 0 rgba(0, 0, 0, 0.2);
    --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -1px rgba(0, 0, 0, 0.2);
    --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -2px rgba(0, 0, 0, 0.2);
    --shadow-hover: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2);
  }
}

.chart-constant-query {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1.5rem;
  background-color: var(--bg-color);
  min-height: 100vh;
}

/* 标题样式 */
.page-title {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 2rem;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 2rem;
  text-align: center;
  justify-content: center;
}

.title-icon {
  color: var(--primary-color);
  font-size: 2.25rem;
}

/* 搜索栏样式 */
.search-container {
  background: var(--card-bg);
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: var(--shadow-md);
  margin-bottom: 2.5rem;
  transition: var(--transition);
}

.search-box {
  position: relative;
  display: flex;
  align-items: center;
  margin-bottom: 0.75rem;
}

.search-icon {
  position: absolute;
  left: 1rem;
  color: var(--text-muted);
  font-size: 1.125rem;
  transition: var(--transition);
}

.search-input {
  width: 100%;
  padding: 0.875rem 1rem 0.875rem 2.75rem;
  border: 2px solid var(--border-color);
  border-radius: 10px;
  font-size: 1rem;
  font-weight: 500;
  transition: var(--transition);
  background: var(--bg-color);
  color: var(--text-primary);
  outline: none;
}

.search-input:focus {
  border-color: var(--primary-color);
  box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1);
  transform: translateY(-1px);
}

.search-input:focus + .search-icon {
  color: var(--primary-color);
  transform: scale(1.1);
}

.clear-btn {
  position: absolute;
  right: 0.5rem;
  background: none;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  padding: 0.625rem;
  border-radius: 8px;
  transition: var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
}

.clear-btn:hover {
  background: rgba(99, 102, 241, 0.1);
  color: var(--primary-color);
  transform: scale(1.1);
}

.search-stats {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--text-secondary);
  font-size: 0.875rem;
  font-weight: 500;
  padding: 0.5rem 1rem;
  background: rgba(99, 102, 241, 0.05);
  border-radius: 8px;
  border-left: 3px solid var(--primary-color);
}

/* 歌曲列表布局 */
.songs-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 2rem;
}

/* 歌曲列表项样式 */
.song-list-item {
  background: var(--card-bg);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: var(--shadow-md);
  transition: var(--transition);
  animation: fadeInUp 0.6s ease-out both;
  cursor: pointer;
  position: relative;
  display: flex;
  align-items: center;
  padding: 1rem;
}

.song-list-item:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-hover);
}

/* 歌曲列表项图片区域 */
.song-list-item__image-wrapper {
  flex-shrink: 0;
  width: 80px;
  height: 80px;
  overflow: hidden;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  border-radius: 8px;
  margin-right: 1rem;
}

@media (prefers-color-scheme: dark) {
  .song-list-item__image-wrapper {
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
  }
}

.song-list-item__image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: var(--transition);
}

/* 移除图片悬停放大效果 */
/* .song-list-item:hover .song-list-item__image {
  transform: scale(1.05);
} */

/* 列表项内容 */
.song-list-item__content {
  flex: 1;
  min-width: 0;
}

.song-list-item__header {
  margin: 0;
}

.song-list-item__name {
  margin: 0 0 0.25rem 0;
  font-size: 1.125rem;
  font-weight: 700;
  color: var(--text-primary);
  line-height: 1.4;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
}

.song-list-item__artist {
  margin: 0;
  font-size: 0.875rem;
  color: var(--text-secondary);
  font-weight: 500;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
}

/* 列表项难度标签 */
.song-list-item__difficulties {
  display: flex;
  gap: 0.625rem;
  flex-wrap: wrap;
  justify-content: flex-end;
}

.difficulty-tag {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 0.4rem 0.6rem;
  border-radius: 8px;
  font-weight: 600;
  min-width: 42px;
  transition: var(--transition);
  box-shadow: var(--shadow-sm);
}

.difficulty-tag:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

.difficulty-tag__value {
  font-size: 0.9375rem;
  font-weight: 700;
  margin-bottom: 0.25rem;
}

.difficulty-tag__image {
  width: 40px;
  height: 16px;
  background-size: contain;
  background-position: center;
  background-repeat: no-repeat;
  filter: none;
  -webkit-filter: none;
}

/* 难度标签基础样式 */
.difficulty-tag {
  color: var(--text-primary);
}

/* PST 难度 */
.difficulty-tag--PST .difficulty-tag__image {
  background-image: url('/src/pages/chart-constant/resource/difficulty/tag-difficulty-past.png');
}

/* PRS 难度 */
.difficulty-tag--PRS .difficulty-tag__image {
  background-image: url('/src/pages/chart-constant/resource/difficulty/tag-difficulty-present.png');
}

/* FTR 难度 */
.difficulty-tag--FTR .difficulty-tag__image {
  background-image: url('/src/pages/chart-constant/resource/difficulty/tag-difficulty-future.png');
}

/* BYD 难度 */
.difficulty-tag--BYD .difficulty-tag__image {
  background-image: url('/src/pages/chart-constant/resource/difficulty/tag-difficulty-beyond.png');
}

/* ETR 难度 */
.difficulty-tag--ETR .difficulty-tag__image {
  background-image: url('/src/pages/chart-constant/resource/difficulty/tag-difficulty-eternal.png');
}

/* 空状态 */
.empty-state {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 4rem 1.5rem;
}

.empty-state__content {
  background: var(--card-bg);
  padding: 3rem 2rem;
  border-radius: 16px;
  box-shadow: var(--shadow-lg);
  text-align: center;
  max-width: 400px;
  width: 100%;
  animation: fadeInUp 0.6s ease-out;
}

.empty-state__icon {
  font-size: 4rem;
  color: var(--text-muted);
  margin-bottom: 1.5rem;
  display: block;
  opacity: 0.5;
}

.empty-state__title {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 0.75rem;
}

.empty-state__text {
  font-size: 1rem;
  color: var(--text-secondary);
  margin-bottom: 2rem;
  line-height: 1.6;
}

.empty-state__button {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.875rem 1.5rem;
  background: var(--primary-color);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: var(--transition);
  box-shadow: var(--shadow-md);
}

.empty-state__button:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
  background: #4f46e5;
}

/* 加载状态 */
.loading-state {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 5rem 1.5rem;
}

.loading-state__content {
  text-align: center;
  background: var(--card-bg);
  padding: 3rem 2rem;
  border-radius: 16px;
  box-shadow: var(--shadow-lg);
  max-width: 400px;
  width: 100%;
}

.loading-spinner {
  width: 60px;
  height: 60px;
  border: 4px solid var(--border-color);
  border-top-color: var(--primary-color);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 1.5rem;
  box-shadow: 0 0 20px rgba(99, 102, 241, 0.2);
}

.loading-state__text {
  font-size: 1.125rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 1rem;
}

.loading-dots {
  display: flex;
  justify-content: center;
  gap: 0.5rem;
}

.loading-dots span {
  width: 10px;
  height: 10px;
  background: var(--primary-color);
  border-radius: 50%;
  animation: bounce 1.4s ease-in-out infinite both;
}

.loading-dots span:nth-child(1) {
  animation-delay: -0.32s;
}

.loading-dots span:nth-child(2) {
  animation-delay: -0.16s;
}

/* 动画 */
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes bounce {
  0%, 80%, 100% {
    transform: scale(0);
  }
  40% {
    transform: scale(1);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .chart-constant-query {
    padding: 1.5rem 1rem;
  }

  .page-title {
    font-size: 1.5rem;
    margin-bottom: 1.5rem;
  }

  .title-icon {
    font-size: 1.75rem;
  }

  .search-container {
    padding: 1.25rem;
    margin-bottom: 2rem;
  }

  .song-list-item {
    padding: 0.75rem;
  }

  .song-list-item__image-wrapper {
    width: 60px;
    height: 60px;
    margin-right: 0.75rem;
  }

  .song-list-item__name {
    font-size: 1rem;
  }

  .song-list-item__difficulties {
    gap: 0.5rem;
  }
}

@media (max-width: 480px) {
  .chart-constant-query {
    padding: 1rem 0.75rem;
  }

  .page-title {
    font-size: 1.25rem;
    flex-direction: column;
    gap: 0.5rem;
  }

  .song-list-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.75rem;
  }

  .song-list-item__image-wrapper {
    width: 100%;
    height: auto;
    padding-top: 56.25%; /* 16:9 比例 */
    position: relative;
    margin-right: 0;
  }

  .song-list-item__image {
    position: absolute;
    top: 0;
    left: 0;
  }

  .song-list-item__difficulties {
    width: 100%;
    justify-content: flex-start;
  }

  .difficulty-tag {
    min-width: 48px;
    padding: 0.5rem 0.75rem;
  }

  .difficulty-tag__value {
    font-size: 1rem;
  }
}
</style>