<template>
  <div class="chat-sidebar">
    <div class="user-info">
         <el-avatar :size="50" :src="userProfile.avatar" shape="square"/>
         <div class="username">{{ userProfile.name }}</div>
    </div>

    <div class="search-bar">
        <input type="text" placeholder="搜索" v-model="searchInput" />
    </div>

    <div class="conversation-list">
        <div 
            v-for="conv in filteredConversations" 
            :key="conv.id" 
            class="conversation-item"
            :class="{ active: currentConversationId === conv.id }"
            @click="selectConversation(conv.id)"
        >
            <el-avatar :size="40" :src="aiProfile.avatar" shape="square"/>
            <div class="conv-info">
                <div class="conv-title">{{ conv.title }}</div>
                <div class="conv-preview">点击查看对话...</div>
            </div>
        </div>
    </div>
  </div>
</template>

<script setup>
import { useChatStore } from '@/stores/chat'
import { storeToRefs } from 'pinia'
import { onMounted, ref, computed } from 'vue'

const store = useChatStore()
const { conversations, currentConversationId, aiProfile, userProfile } = storeToRefs(store)
const searchInput = ref('')

const filteredConversations = computed(() => {
    const keyword = searchInput.value.trim().toLowerCase()
    if (!keyword) return conversations.value
    return conversations.value.filter((conv) => {
        const title = (conv.title || '').toLowerCase()
        return title.includes(keyword)
    })
})

const selectConversation = (id) => {
    store.currentConversationId = id
}

onMounted(async () => {
    // 初始化创建一个会话方便演示，但不自动进入
    if (conversations.value.length === 0) {
        await store.createNewConversation()
        store.currentConversationId = null
    }
})
</script>

<style scoped>
.chat-sidebar {
  width: 100%;
  height: 100%;
  background-color: #ededed;
  display: flex;
  flex-direction: column;
}

.user-info {
    padding: 20px;
    display: flex;
    align-items: center;
}

.username {
    margin-left: 10px;
    font-weight: bold;
    color: #333;
}


.search-bar {
    padding: 0 10px 10px;
}

.search-bar input {
    width: 100%;
    padding: 5px;
    border-radius: 4px;
    border: 1px solid #ccc;
    background: #dcdcdc;
    font-size: 12px;
}

.conversation-list {
    flex: 1;
    overflow-y: auto;
}

.conversation-item {
    display: flex;
    padding: 12px;
    cursor: pointer;
    position: relative;
    transition: background 0.2s;
}

.conversation-item:hover {
    background-color: #dcdcdc;
}

.conversation-item.active {
    background-color: #c6c6c6;
}

.conv-info {
    margin-left: 10px;
    flex: 1;
    overflow: hidden;
}

.conv-title {
    font-size: 14px;
    font-weight: 500;
    color: #000;
    margin-bottom: 4px;
}

.conv-preview {
    font-size: 12px;
    color: #999;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

</style>
