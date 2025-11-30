<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';

// 定义常量
const DIFFICULTY_NAMES = ['PST', 'PRS', 'FTR', 'BYD', 'ETR'] as const;

// 定义数据结构
interface LocalizedString {
  [key: string]: string;
}

interface BgDaynight {
  day: string;
  night: string;
}

interface Difficulty {
  ratingClass: number;
  chartDesigner: string;
  jacketDesigner: string;
  rating: number;
  ratingPlus: boolean;
  legacy11: boolean;
  plusFingers: boolean;
  title_localized?: LocalizedString;
  jacket_night?: string;
  jacketOverride?: boolean;
  audioOverride?: boolean;
  hidden_until_unlocked?: boolean;
  bg?: string;
  world_unlock?: boolean;
  date?: number;
  version?: string;
}

interface Song {
  idx: number;
  id: string;
  title_localized: LocalizedString;
  artist: string;
  artist_localized?: LocalizedString;
  bpm: string;
  bpm_base: number;
  set: string;
  purchase: string;
  category?: string;
  audioPreview?: number;
  audioPreviewEnd?: number;
  side: number;
  bg: string;
  bg_inverse?: string;
  bg_daynight?: BgDaynight;
  date: number;
  version?: string;
  world_unlock?: boolean;
  remote_dl?: boolean;
  byd_local_unlock?: boolean;
  songlist_hidden?: boolean;
  no_pp?: boolean;
  source_localized?: LocalizedString;
  source_copyright?: string;
  no_stream?: boolean;
  jacket_localized?: LocalizedString;
  difficulties: Difficulty[];
}

interface Songlist {
  songs: Song[];
}

// 状态管理
const songlist = ref<Songlist>({ songs: [] });
const selectedSongIndex = ref(-1);
const isLoading = ref(false);
const errorMessage = ref('');
const successMessage = ref('');
const fileInputRef = ref<HTMLInputElement | null>(null);

// 计算属性
const selectedSong = computed(() => {
  if (selectedSongIndex.value >= 0 && selectedSongIndex.value < songlist.value.songs.length) {
    return songlist.value.songs[selectedSongIndex.value];
  }
  return null;
});

// 示例数据，根据example.txt生成
const exampleSong: Song = {
  idx: 1,
  id: "example_song",
  title_localized: {
    en: "Example Song",
    ja: "サンプルソング",
    "zh-Hans": "示例歌曲"
  },
  artist: "Example Artist",
  artist_localized: {
    en: "Example Artist",
    ja: "サンプルアーティスト",
    "zh-Hans": "示例艺术家"
  },
  bpm: "120-240",
  bpm_base: 120,
  set: "example_pack",
  purchase: "example_pack",
  category: "original",
  audioPreview: 0,
  audioPreviewEnd: 30000,
  side: 0,
  bg: "example_bg",
  date: Date.now() / 1000,
  version: "3.0.0",
  difficulties: [
    {
      ratingClass: 0,
      chartDesigner: "Example Chart Designer",
      jacketDesigner: "Example Jacket Designer",
      rating: 3,
      ratingPlus: false,
      legacy11: false,
      plusFingers: false
    },
    {
      ratingClass: 1,
      chartDesigner: "Example Chart Designer",
      jacketDesigner: "Example Jacket Designer",
      rating: 6,
      ratingPlus: false,
      legacy11: false,
      plusFingers: false
    },
    {
      ratingClass: 2,
      chartDesigner: "Example Chart Designer",
      jacketDesigner: "Example Jacket Designer",
      rating: 9,
      ratingPlus: true,
      legacy11: false,
      plusFingers: false
    },
    {
      ratingClass: 3,
      chartDesigner: "Example Chart Designer",
      jacketDesigner: "Example Jacket Designer",
      rating: 11,
      ratingPlus: true,
      legacy11: false,
      plusFingers: false
    }
  ]
};

// 初始化示例数据
onMounted(() => {
  songlist.value.songs.push(exampleSong);
  selectedSongIndex.value = 0;
});

// 添加新歌曲
const addSong = () => {
  const newSong: Song = {
    ...exampleSong,
    idx: songlist.value.songs.length + 1,
    id: `new_song_${songlist.value.songs.length + 1}`,
    title_localized: {
      en: `New Song ${songlist.value.songs.length + 1}`
    },
    date: Date.now() / 1000
  };
  songlist.value.songs.push(newSong);
  selectedSongIndex.value = songlist.value.songs.length - 1;
};

// 删除歌曲
const deleteSong = (index: number) => {
  if (confirm('确定要删除这首歌吗？')) {
    songlist.value.songs.splice(index, 1);
    if (selectedSongIndex.value === index) {
      selectedSongIndex.value = Math.min(index, songlist.value.songs.length - 1);
    } else if (selectedSongIndex.value > index) {
      selectedSongIndex.value--;
    }
  }
};

// 导出JSON文件
const exportJson = () => {
  try {
    // 将songlist数据转换为JSON字符串
    const jsonString = JSON.stringify(songlist.value, null, 2);
    
    // 创建Blob对象
    const blob = new Blob([jsonString], { type: 'application/json;charset=utf-8;' });
    
    // 直接使用navigator API下载文件
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'songlist.json';
    
    // 确保链接在DOM中，避免某些浏览器的安全限制
    link.style.display = 'none';
    document.body.appendChild(link);
    
    // 使用requestAnimationFrame确保DOM已更新
    requestAnimationFrame(() => {
      link.click();
      
      // 延迟清理，确保下载已开始
      setTimeout(() => {
        document.body.removeChild(link);
        URL.revokeObjectURL(url);
      }, 100);
    });
    
    successMessage.value = 'JSON文件已成功导出到下载目录';
    setTimeout(() => {
      successMessage.value = '';
    }, 3000);
    
  } catch (error) {
    console.error('导出失败:', error);
    errorMessage.value = '导出失败：' + (error as Error).message;
    setTimeout(() => {
      errorMessage.value = '';
    }, 3000);
  }
};

// 切换难度开关
const toggleDifficulty = (ratingClass: number) => {
  if (!selectedSong.value) return;
  
  const existingIndex = selectedSong.value.difficulties.findIndex(d => d.ratingClass === ratingClass);
  
  if (existingIndex > -1) {
    // 移除难度
    selectedSong.value.difficulties.splice(existingIndex, 1);
  } else {
    // 添加新难度
    const newDifficulty: Difficulty = {
      ratingClass,
      chartDesigner: '',
      jacketDesigner: '',
      rating: 0,
      ratingPlus: false,
      legacy11: false,
      plusFingers: false
    };
    selectedSong.value.difficulties.push(newDifficulty);
    // 按ratingClass排序
    selectedSong.value.difficulties.sort((a, b) => a.ratingClass - b.ratingClass);
  }
};

// 处理文件选择
const handleFileChange = (event: Event) => {
  const target = event.target as HTMLInputElement;
  const file = target.files?.[0];
  if (file) {
    isLoading.value = true;
    const reader = new FileReader();
    
    reader.onload = (e) => {
      try {
        const content = e.target?.result as string;
        const loadedSonglist = JSON.parse(content);
        
        // 验证加载的数据格式
        if (loadedSonglist && Array.isArray(loadedSonglist.songs)) {
          songlist.value = loadedSonglist;
          selectedSongIndex.value = songlist.value.songs.length > 0 ? 0 : -1;
          isLoading.value = false;
          successMessage.value = 'Songlist已成功加载';
          setTimeout(() => {
            successMessage.value = '';
          }, 3000);
        } else {
          throw new Error('无效的songlist格式');
        }
      } catch (error) {
        console.error('加载失败:', error);
        isLoading.value = false;
        errorMessage.value = '加载失败：' + (error as Error).message;
        setTimeout(() => {
          errorMessage.value = '';
        }, 3000);
      }
    };
    
    reader.onerror = () => {
      isLoading.value = false;
      errorMessage.value = '文件读取失败';
      setTimeout(() => {
        errorMessage.value = '';
      }, 3000);
    };
    
    reader.readAsText(file, 'utf-8');
  }
  // 重置文件输入，允许重复选择同一文件
  if (target) {
    target.value = '';
  }
};

// 加载songlist
const loadSonglist = () => {
  // 创建文件输入元素（如果不存在）
  if (!fileInputRef.value) {
    const fileInput = document.createElement('input');
    fileInput.type = 'file';
    fileInput.accept = '.json';
    fileInput.onchange = handleFileChange;
    fileInputRef.value = fileInput;
  }
  // 触发文件选择对话框
  fileInputRef.value?.click();
};
</script>

<template>
  <div class="songlist-editor">
    <div class="editor-header">
      <h2>Songlist 编辑器</h2>
      <div class="header-actions">
        <button @click="loadSonglist" :disabled="isLoading">
          <i class="fas fa-folder-open"></i> 加载
        </button>
        <button @click="exportJson">
          <i class="fas fa-download"></i> 导出JSON
        </button>
        <button @click="addSong">
          <i class="fas fa-plus"></i> 添加歌曲
        </button>
      </div>
    </div>
    
    <!-- 消息提示 -->
    <div v-if="successMessage" class="message success">
      {{ successMessage }}
    </div>
    <div v-if="errorMessage" class="message error">
      {{ errorMessage }}
    </div>
    
    <div class="editor-content">
      <!-- 歌曲列表 -->
      <div class="song-list">
        <h3>歌曲列表</h3>
        <div class="song-items">
          <div
            v-for="(song, index) in songlist.songs"
            :key="index"
            class="song-item"
            :class="{ active: selectedSongIndex === index }"
            @click="selectedSongIndex = index"
          >
            <div class="song-info">
              <div class="song-title">{{ song.title_localized.en || song.title_localized.ja || '无标题' }}</div>
              <div class="song-artist">{{ song.artist }}</div>
            </div>
            <button class="delete-btn" @click.stop="deleteSong(index)">
              <i class="fas fa-trash"></i>
            </button>
          </div>
        </div>
      </div>
      
      <!-- 隐藏的文件输入 -->
      <input 
        type="file" 
        ref="fileInputRef"
        class="hidden-file-input"
        accept=".json"
        @change="handleFileChange"
        style="display: none;"
      />
      
      <!-- 歌曲编辑区 -->
      <div class="song-editor" v-if="selectedSong">
        <h3>编辑歌曲</h3>
        <div class="editor-form">
          <div class="form-section">
            <h4>基本信息</h4>
            <div class="form-row">
              <div class="form-group">
                <label>idx</label>
                <input v-model.number="selectedSong.idx" type="number" />
              </div>
              <div class="form-group">
                <label>id</label>
                <input v-model="selectedSong.id" type="text" />
              </div>
            </div>
            
            <div class="form-group">
              <label>英文标题</label>
              <input v-model="selectedSong.title_localized.en" type="text" />
            </div>
            
            <div class="form-group">
              <label>日文标题</label>
              <input v-model="selectedSong.title_localized.ja" type="text" />
            </div>
            
            <div class="form-group">
              <label>中文标题</label>
              <input v-model="selectedSong.title_localized['zh-Hans']" type="text" />
            </div>
            
            <div class="form-row">
              <div class="form-group">
                <label>艺术家</label>
                <input v-model="selectedSong.artist" type="text" />
              </div>
              <div class="form-group">
                <label>bpm</label>
                <input v-model="selectedSong.bpm" type="text" />
              </div>
              <div class="form-group">
                <label>bpm_base</label>
                <input v-model.number="selectedSong.bpm_base" type="number" step="0.1" />
              </div>
            </div>
          </div>
          
          <div class="form-section">
            <h4>难度开关</h4>
            <div class="difficulty-toggle-section">
              <div v-for="(difficultyName, ratingClass) in DIFFICULTY_NAMES" :key="ratingClass" class="difficulty-toggle-item">
                <label class="difficulty-toggle">
                  <input 
                    type="checkbox" 
                    :checked="selectedSong.difficulties.some(d => d.ratingClass === ratingClass)" 
                    @change="toggleDifficulty(ratingClass)"
                  />
                  <span class="toggle-slider"></span>
                  <span class="toggle-label">{{ difficultyName }}</span>
                </label>
              </div>
            </div>
          </div>
          
          <div class="form-section">
            <h4>难度信息</h4>
            <div v-for="(difficulty, diffIndex) in selectedSong.difficulties" :key="diffIndex" class="difficulty-item">
              <div class="difficulty-header">
                <h5>
                  {{ DIFFICULTY_NAMES[difficulty.ratingClass] }} 
                  难度
                </h5>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label>谱师</label>
                  <input v-model="difficulty.chartDesigner" type="text" />
                </div>
                <div class="form-group">
                  <label>封面绘师</label>
                  <input v-model="difficulty.jacketDesigner" type="text" />
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label>等级</label>
                  <input v-model.number="difficulty.rating" type="number" />
                </div>
                <div class="form-group checkbox">
                  <input v-model="difficulty.ratingPlus" type="checkbox" id="ratingPlus-{{ diffIndex }}" />
                  <label for="ratingPlus-{{ diffIndex }}">+ 号</label>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <!-- 未选择歌曲时的提示 -->
      <div class="no-selection" v-else>
        <p>请从左侧选择一首歌曲进行编辑，或点击"添加歌曲"创建新歌曲</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.songlist-editor {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid #e0e0e0;
}

.editor-header h2 {
  margin: 0;
  font-size: 1.5rem;
}

.header-actions {
    display: flex;
    gap: 10px;
  }

  .header-actions button {
    background-color: white;
    border: 1px solid var(--border-color);
    color: var(--text-color);
    transition: all 0.25s ease;
  }

  .header-actions button:hover {
    background-color: var(--primary-color);
    border-color: var(--primary-color);
    color: white;
    transform: translateY(-1px);
    box-shadow: var(--shadow-md);
  }

  .header-actions button:active {
    transform: translateY(0);
    box-shadow: var(--shadow-sm);
  }

.message {
  padding: 10px 15px;
  border-radius: 4px;
  margin-bottom: 15px;
  font-weight: 500;
}

.message.success {
    background-color: rgba(16, 185, 129, 0.1);
    color: var(--success-color);
    border: 1px solid var(--success-color);
  }

  .message.error {
    background-color: rgba(239, 68, 68, 0.1);
    color: var(--error-color);
    border: 1px solid var(--error-color);
  }

.editor-content {
  display: flex;
  gap: 20px;
  flex: 1;
  overflow: hidden;
}

.song-list {
  width: 300px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.song-list h3 {
  margin: 0;
  padding: 15px;
  background-color: #f5f5f5;
  border-bottom: 1px solid #e0e0e0;
  font-size: 1rem;
}

.song-items {
  overflow-y: auto;
  flex: 1;
}

.song-item {
  padding: 15px;
  border-bottom: 1px solid #e0e0e0;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: background-color 0.2s;
}

.song-item:hover {
  background-color: #f5f5f5;
}

.song-item.active {
    background-color: rgba(99, 102, 241, 0.1);
    border-left: 3px solid var(--primary-color);
  }

.song-info {
  flex: 1;
}

.song-title {
  font-weight: 600;
  margin-bottom: 5px;
}

.song-artist {
  font-size: 0.85rem;
  color: #666;
}

.delete-btn {
    background-color: transparent;
    border: none;
    color: var(--error-color);
    cursor: pointer;
    padding: 5px;
    border-radius: 4px;
    transition: all 0.2s ease;
  }

  .delete-btn:hover {
    background-color: rgba(239, 68, 68, 0.1);
    transform: scale(1.1);
  }

.song-editor {
  flex: 1;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.song-editor h3 {
  margin: 0;
  padding: 15px;
  background-color: #f5f5f5;
  border-bottom: 1px solid #e0e0e0;
  font-size: 1rem;
}

.editor-form {
  padding: 15px;
  overflow-y: auto;
  flex: 1;
}

.form-section {
  margin-bottom: 25px;
}

.form-section h4 {
  margin: 0 0 15px 0;
  font-size: 0.95rem;
  color: #333;
  border-bottom: 1px solid #e0e0e0;
  padding-bottom: 5px;
}

.form-row {
  display: flex;
  gap: 15px;
  margin-bottom: 15px;
  flex-wrap: wrap;
}

.form-group {
  flex: 1;
  min-width: 200px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-size: 0.85rem;
  font-weight: 500;
  color: #555;
}

.form-group input {
  width: 100%;
  padding: 8px 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
}

.form-group input:focus {
    outline: none;
    border-color: var(--primary-color);
    box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.2);
  }

.form-group.checkbox {
  display: flex;
  align-items: center;
  min-width: auto;
}

.form-group.checkbox label {
  margin-bottom: 0;
  margin-left: 8px;
  cursor: pointer;
}

.difficulty-item {
  margin-bottom: 20px;
  padding: 15px;
  background-color: #fafafa;
  border-radius: 6px;
  border: 1px solid #e0e0e0;
}

.difficulty-header {
  margin-bottom: 15px;
}

.difficulty-toggle-section {
  display: flex;
  flex-wrap: wrap;
  gap: 15px;
  margin-bottom: 20px;
}

.difficulty-toggle-item {
  flex: 1;
  min-width: 120px;
}

.difficulty-toggle {
  display: flex;
  align-items: center;
  cursor: pointer;
  user-select: none;
}

.difficulty-toggle input[type="checkbox"] {
  opacity: 0;
  position: absolute;
}

.toggle-slider {
  position: relative;
  display: inline-block;
  width: 40px;
  height: 20px;
  background-color: #ccc;
  border-radius: 20px;
  margin-right: 10px;
  transition: all 0.3s ease;
}

.toggle-slider:before {
  position: absolute;
  content: "";
  height: 16px;
  width: 16px;
  left: 2px;
  bottom: 2px;
  background-color: white;
  border-radius: 50%;
  transition: all 0.3s ease;
}

.difficulty-toggle input[type="checkbox"]:checked + .toggle-slider {
  background-color: var(--primary-color);
}

.difficulty-toggle input[type="checkbox"]:checked + .toggle-slider:before {
  transform: translateX(20px);
}

.toggle-label {
  font-weight: 500;
  font-size: 0.9rem;
}

.difficulty-header {
  margin-bottom: 15px;
}

.difficulty-header h5 {
  margin: 0;
  font-size: 0.9rem;
  color: #333;
}



.no-selection {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px dashed #ccc;
  border-radius: 8px;
  color: #666;
  font-style: italic;
}

/* 深色模式适配 */
@media (prefers-color-scheme: dark) {
  .song-list,
  .song-editor {
    border-color: var(--border-color);
  }
  
  .song-list h3,
  .song-editor h3 {
    background-color: var(--sidebar-active);
    border-bottom-color: var(--border-color);
  }
  
  .song-item {
    border-bottom-color: var(--border-color);
  }
  
  .song-item:hover {
    background-color: var(--sidebar-hover);
  }
  
  .song-item.active {
    background-color: rgba(99, 102, 241, 0.15);
    border-left-color: var(--primary-color);
  }
  
  .song-artist {
    color: #aaa;
  }
  
  .delete-btn:hover {
    background-color: rgba(239, 68, 68, 0.2);
  }
  
  .form-section h4 {
    border-bottom-color: var(--border-color);
    color: #eee;
  }
  
  .form-group label {
    color: #ccc;
  }
  
  .form-group input {
    background-color: #1f2937;
    border-color: var(--border-color);
    color: #fff;
  }
  
  .difficulty-item {
    background-color: var(--sidebar-hover);
    border-color: var(--border-color);
  }
  
  .difficulty-header h5 {
    color: #eee;
  }
  
  
  
  .no-selection {
    border-color: var(--border-color);
    color: #aaa;
  }
  
  .header-actions button {
    background-color: #1f2937;
    border-color: var(--border-color);
    color: #fff;
  }
  
  .header-actions button:hover {
    background-color: var(--primary-color);
    border-color: var(--primary-color);
    color: white;
  }
}
</style>