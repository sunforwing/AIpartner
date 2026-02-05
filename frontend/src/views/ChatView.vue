<template>
  <div class="chat-view">
    <div class="main-container">
        <transition name="slide-fade" mode="out-in">
            <ChatSidebar v-if="!store.currentConversationId" class="view-item" />
            <ChatWindow v-else class="view-item" />
        </transition>
    </div>
  </div>
</template>

<script setup>
import ChatSidebar from '@/components/ChatSidebar.vue'
import ChatWindow from '@/components/ChatWindow.vue'
import { useChatStore } from '@/stores/chat'

const store = useChatStore()
</script>

<style scoped>
.chat-view {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #333;
}

.main-container {
    width: 375px; /* Mobile width */
    height: 812px; /* Mobile height */
    max-width: 100vw;
    max-height: 100vh;
    display: flex;
    background-color: #ededed;
    border-radius: 0;
    overflow: hidden;
    position: relative;
}

.view-item {
    width: 100%;
    height: 100%;
}

.slide-fade-enter-active {
  transition: all 0.2s ease-out;
}

.slide-fade-leave-active {
  transition: all 0.2s cubic-bezier(1, 0.5, 0.8, 1);
}

.slide-fade-enter-from,
.slide-fade-leave-to {
  transform: translateX(10px);
  opacity: 0;
}

@media (min-width: 768px) {
    .main-container {
        border-radius: 12px; /* Slight radius on desktop */
        box-shadow: 0 0 20px rgba(0,0,0,0.5);
    }
}
</style>
