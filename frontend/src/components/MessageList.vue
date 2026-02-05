<template>
  <div class="message-list" ref="listRef">
    <MessageItem 
      v-for="(msg, index) in messages" 
      :key="index" 
      :message="msg"
      :aiAvatar="aiProfile.avatar"
      :userAvatar="userProfile.avatar"
      @avatar-click="(role) => $emit('avatar-click', role)"
    />
  </div>
</template>

<script setup>
import { nextTick, watch, ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useChatStore } from '@/stores/chat'
import MessageItem from './MessageItem.vue'

const emit = defineEmits(['avatar-click'])
const store = useChatStore()
const { messages, isLoading, aiProfile, userProfile } = storeToRefs(store)
const listRef = ref(null)

const scrollToBottom = async () => {
    await nextTick()
    if (listRef.value) {
        listRef.value.scrollTop = listRef.value.scrollHeight
    }
}

// 监听消息变化，自动滚动
watch(() => messages.value.length, scrollToBottom)
watch(isLoading, (newVal) => {
    if (newVal) scrollToBottom()
})

</script>

<style scoped>
.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background-color: #f5f5f5;
}
</style>
