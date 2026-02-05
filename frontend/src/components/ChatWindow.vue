<template>
  <div class="chat-window">
    <div class="chat-header">
        <div class="header-left">
          <button class="nav-back" @click="goBack">
            <svg width="12" height="20" viewBox="0 0 12 20" fill="none">
              <path d="M10 2L2 10L10 18" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </button>
          <div class="header-name">{{ aiProfile.name }}</div>
        </div>
        <div class="header-typing" v-if="isLoading">
          <span class="typing-text">对方正在输入中</span>
          <span class="dot"></span>
          <span class="dot"></span>
          <span class="dot"></span>
        </div>
        <button class="header-options" @click="openSettings">···</button>
    </div>
    <MessageList @avatar-click="handleAvatarClick" />
    <ChatInput />
    <ChatSettingsDrawer 
      :visible="showSettings" 
      :showProfileInitially="showProfileInitially"
      @close="showSettings = false" 
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useChatStore } from '@/stores/chat'
import { storeToRefs } from 'pinia'
import MessageList from './MessageList.vue'
import ChatInput from './ChatInput.vue'
import ChatSettingsDrawer from './ChatSettingsDrawer.vue'

const store = useChatStore()
const { aiProfile, isLoading } = storeToRefs(store)
const showSettings = ref(false)
const showProfileInitially = ref(false)

const goBack = () => {
    store.currentConversationId = null
}

const openSettings = () => {
  showProfileInitially.value = false
  showSettings.value = true
}

const handleAvatarClick = (role) => {
  // 无论点击谁的头像，只要不是用户自己，就显示详情
  // 如果未来需要显示用户自己的详情，可以在这里扩展
  if (role !== 'user') {
    showProfileInitially.value = true
    showSettings.value = true
  }
}
</script>

<style scoped>
.chat-window {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #f5f5f5;
  position: relative; /* 关键：让内部绝对定位元素相对于它定位 */
  overflow: hidden;   /* 防止抽屉溢出 */
}

.chat-header {
    height: 60px;
    border-bottom: 1px solid #e7e7e7;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 20px;
    background-color: #f5f5f5;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 15px;
}

.nav-back {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  cursor: pointer;
  background: none;
  border: none;
  padding: 0;
}

.header-name {
    font-size: 18px;
    font-weight: bold;
    color: #333;
}

.header-options {
  font-size: 20px;
  color: #333;
  cursor: pointer;
  background: transparent;
  border: none;
}

.header-typing {
  display: flex;
  align-items: center;
  gap: 4px;
  color: #999;
  font-size: 12px;
}

.header-typing .dot {
  width: 5px;
  height: 5px;
  background: #999;
  border-radius: 50%;
  animation: blink 1.2s infinite ease-in-out;
}

.header-typing .dot:nth-child(3) {
  animation-delay: 0.2s;
}

.header-typing .dot:nth-child(4) {
  animation-delay: 0.4s;
}

@keyframes blink {
  0%, 80%, 100% { opacity: 0.2; }
  40% { opacity: 1; }
}
</style>
