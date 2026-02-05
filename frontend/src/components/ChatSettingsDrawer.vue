<template>
  <div v-if="visible" class="drawer-mask" @click.self="onClose">
    <div class="drawer">
      <FriendProfile 
        v-if="showProfile" 
        @back="handleProfileBack"
        @to-chat="onClose" 
      />
      
      <template v-else>
        <div class="nav-bar">
          <div class="nav-back" @click="onClose">
            <svg width="12" height="20" viewBox="0 0 12 20" fill="none">
              <path d="M10 2L2 10L10 18" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
        </div>

        <div class="drawer-content">
          <div class="members-area">
            <div class="member-item" @click="showProfile = true">
              <img :src="aiProfile.avatar" class="avatar" />
              <div class="name">{{ aiProfile.name }}</div>
            </div>
            <div class="member-item">
              <div class="add-btn"></div>
            </div>
          </div>
          <div class="divider"></div>

          <div class="search-area">
            <div class="section-label">查找聊天记录</div>
            <div class="search-box">
              <input
                type="text"
                v-model="searchInput"
                placeholder="输入关键词"
              />
              <button class="search-btn" @click="applySearch">搜索</button>
            </div>
          </div>

          <div class="divider"></div>

          <div class="switch-item">
            <span>消息免打扰</span>
            <label class="switch">
              <input type="checkbox" v-model="settings.mute" />
              <span class="slider"></span>
            </label>
          </div>

          <div class="switch-item">
            <span>置顶聊天</span>
            <label class="switch">
              <input type="checkbox" v-model="settings.pin" />
              <span class="slider"></span>
            </label>
          </div>

          <div class="divider"></div>

          <button class="danger-btn" @click="showClearConfirm = true">清空聊天记录</button>
          
          <div v-if="showClearConfirm" class="confirm-box">
            <div class="confirm-text">确定清空聊天记录吗？</div>
            <div class="confirm-actions">
              <button class="ghost-btn" @click="showClearConfirm = false">取消</button>
              <button class="danger-btn" @click="handleClear">确定</button>
            </div>
          </div>

          <button v-if="searchKeyword" class="ghost-btn" @click="clearHighlight">清除搜索高亮</button>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { storeToRefs } from 'pinia'
import { useChatStore } from '@/stores/chat'
import FriendProfile from './FriendProfile.vue'

const props = defineProps({
  visible: {
    type: Boolean,
    default: false
  },
  showProfileInitially: {
     type: Boolean,
     default: false
  }
})

const emit = defineEmits(['close'])

const store = useChatStore()
const { aiProfile, settings, searchKeyword } = storeToRefs(store)
const searchInput = ref('')
const showClearConfirm = ref(false)
const showProfile = ref(false)

// 当 visible 变为 true 时，根据 showProfileInitially 设置 showProfile
watch(
  [() => props.visible, () => props.showProfileInitially],
  ([newVisible, newInitial]) => {
    if (newVisible) {
      // 只要打开，就检查 initial 状态
      // 如果处于打开状态时 initial 变了（虽然不太可能，因为是在打开前设置的），也响应一下
       if (newInitial) {
          showProfile.value = true
       } else {
          showProfile.value = false
       }
    }
  }
)

watch(
  settings,
  (newSettings) => {
    store.setSettings({ ...newSettings })
  },
  { deep: true }
)

const onClose = () => emit('close')

const handleProfileBack = () => {
  if (props.showProfileInitially) {
    emit('close')
  } else {
    showProfile.value = false
  }
}

const applySearch = () => {
  store.setSearchKeyword(searchInput.value.trim())
}

const clearHighlight = () => {
  store.setSearchKeyword('')
  searchInput.value = ''
}

const handleClear = async () => {
  await store.clearHistory()
  showClearConfirm.value = false
  emit('close')
}
</script>

<style scoped>
.drawer-mask {
  position: absolute; /* 改为 absolute，相对于父容器定位 */
  inset: 0;
  background: rgba(0, 0, 0, 0.2); /* 稍微加深一点点，突出层次 */
  display: flex;
  justify-content: flex-end;
  z-index: 100;
}

.drawer {
  width: 100%; /* 全屏显示，更符合 App 里的“聊天信息”页 */
  height: 100%;
  background: #fff;
  padding: 0; /* 改为0，内部自行控制内边距 */
  box-sizing: border-box;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.nav-bar {
  height: 60px; /* 与 ChatHeader 高度一致 */
  display: flex;
  align-items: center;
  padding: 0 20px; /* 与 ChatHeader 内边距一致 */
  border-bottom: 1px solid #e7e7e7;
  background-color: #f5f5f5; /* 与 ChatHeader 背景一致 */
  flex-shrink: 0;
}

.nav-back {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.nav-title {
  font-size: 16px;
  font-weight: 600;
  margin-left: 10px;
}

.drawer-content {
  padding: 20px;
  flex: 1;
  overflow-y: auto;
}

.members-area {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  background-color: #fff;
}

.member-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  width: 52px;
}

.avatar {
  width: 48px;
  height: 48px;
  border-radius: 6px;
  object-fit: cover;
}

.name {
  font-size: 13px;
  color: #666;
  text-align: center;
  width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.add-btn {
  width: 48px;
  height: 48px;
  border-radius: 6px;
  border: 1px dashed #cfcfcf;
  position: relative;
  opacity: 0.6;
  box-sizing: border-box;
}

.add-btn::before,
.add-btn::after {
  content: '';
  position: absolute;
  background: #999;
}

.add-btn::before {
  width: 18px;
  height: 2px;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
}

.add-btn::after {
  width: 2px;
  height: 18px;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%);
}

.section-label {
  font-size: 14px;
  color: #333;
  margin-bottom: 8px;
}

.search-area {
 margin-bottom: 5px;
}

.divider {
  height: 1px;
  background: #f0f0f0;
  margin: 16px 0;
}

.menu-item,
.switch-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 0;
  font-size: 15px;
  color: #333;
}

.search-box {
  display: flex;
  gap: 8px;
  align-items: center;
}

.search-box input {
  flex: 1;
  height: 34px;
  border: 1px solid #e5e5e5;
  border-radius: 6px;
  padding: 0 10px;
  font-size: 14px;
}

.search-btn {
  height: 34px;
  padding: 0 12px;
  border: none;
  border-radius: 6px;
  background: #07c160;
  color: #fff;
  font-size: 14px;
  cursor: pointer;
}

.arrow {
  color: #bbb;
  font-size: 18px;
}

.switch {
  position: relative;
  display: inline-block;
  width: 46px;
  height: 26px;
}

.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.slider {
  position: absolute;
  cursor: pointer;
  inset: 0;
  background: #ccc;
  transition: .2s;
  border-radius: 20px;
}

.slider::before {
  content: '';
  position: absolute;
  height: 20px;
  width: 20px;
  left: 3px;
  top: 3px;
  background: #fff;
  transition: .2s;
  border-radius: 50%;
}

.switch input:checked + .slider {
  background: #07c160;
}

.switch input:checked + .slider::before {
  transform: translateX(20px);
}

.danger-btn {
  width: 100%;
  padding: 12px;
  border: none;
  background: #fff;
  color: #ff4d4f;
  font-size: 15px;
  cursor: pointer;
}

.ghost-btn {
  width: 100%;
  padding: 10px;
  border: 1px solid #e5e5e5;
  background: #fafafa;
  color: #666;
  font-size: 14px;
  cursor: pointer;
  margin-top: 10px;
}

.confirm-box {
  border: 1px solid #f1f1f1;
  background: #fafafa;
  border-radius: 8px;
  padding: 12px;
  margin-top: 10px;
}

.confirm-text {
  font-size: 14px;
  color: #666;
  margin-bottom: 10px;
}

.confirm-actions {
  display: flex;
  gap: 8px;
}

@media (min-width: 1024px) {
  .drawer {
    width: 100%; /* 在容器内也占满，因为是“详情页”概念 */
  }
}
</style>
