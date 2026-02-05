<template>
  <div class="message-item" :class="{ 'message-mine': isMine }">
    <div class="avatar" @click="onAvatarClick">
      <el-avatar :size="40" :src="avatarSrc" shape="square" />
    </div>
    <div class="content-wrapper">
      <div v-if="showTime" class="time">{{ formattedTime }}</div>
      <div class="bubble-container">
        <div class="bubble" v-if="message.type !== 'image' && message.type !== 'file'">
          <template v-if="segments.length">
            <span
              v-for="(seg, idx) in segments"
              :key="idx"
              :class="{ highlight: seg.highlight }"
            >
              {{ seg.text }}
            </span>
          </template>
          <template v-else>
            {{ message.content }}
          </template>
        </div>

        <div class="bubble attachment" v-else>
          <img
            v-if="message.type === 'image'"
            class="image-attachment"
            :src="message.url"
            :alt="message.name || 'image'"
          />
          <a
            v-else
            class="file-attachment"
            :href="message.url"
            :download="message.name"
            target="_blank"
          >
            <div class="file-name">{{ message.name || '文件' }}</div>
            <div class="file-size" v-if="message.size">{{ formatSize(message.size) }}</div>
          </a>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useChatStore } from '@/stores/chat'
import { storeToRefs } from 'pinia'

const props = defineProps({
  message: {
    type: Object,
    required: true
  },
  aiAvatar: String,
  userAvatar: String
})

const emit = defineEmits(['avatar-click'])

const store = useChatStore()
const { searchKeyword } = storeToRefs(store)

const isMine = computed(() => props.message.role === 'user')
const avatarSrc = computed(() => isMine.value ? props.userAvatar : props.aiAvatar)

const onAvatarClick = () => {
  emit('avatar-click', props.message.role)
}

const formatSize = (bytes) => {
  if (!bytes && bytes !== 0) return ''
  if (bytes < 1024) return `${bytes} B`
  const kb = bytes / 1024
  if (kb < 1024) return `${kb.toFixed(1)} KB`
  const mb = kb / 1024
  return `${mb.toFixed(1)} MB`
}


const showTime = computed(() => {
    // 简略实现：可以增加逻辑判断是否显示时间
    return true 
})

const formattedTime = computed(() => {
    if (!props.message.timestamp) return ''
    const date = new Date(props.message.timestamp)
    return date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})
})

const segments = computed(() => {
  const keyword = (searchKeyword.value || '').trim()
  const text = props.message.content || ''
  if (!keyword) return []
  const lowerText = text.toLowerCase()
  const lowerKeyword = keyword.toLowerCase()
  const result = []
  let start = 0
  let index = lowerText.indexOf(lowerKeyword)
  while (index !== -1) {
    if (index > start) {
      result.push({ text: text.slice(start, index), highlight: false })
    }
    result.push({ text: text.slice(index, index + keyword.length), highlight: true })
    start = index + keyword.length
    index = lowerText.indexOf(lowerKeyword, start)
  }
  if (start < text.length) {
    result.push({ text: text.slice(start), highlight: false })
  }
  return result
})
</script>

<style scoped>
.message-item {
  display: flex;
  margin-bottom: 20px;
  align-items: flex-start;
}

.message-mine {
  flex-direction: row-reverse;
}

.avatar {
  margin: 0 10px;
  cursor: pointer;
  z-index: 10;
  position: relative;
}

.content-wrapper {
  display: flex;
  flex-direction: column;
  max-width: 70%;
}

.message-mine .content-wrapper {
  align-items: flex-end;
}

.time {
  font-size: 12px;
  color: #b2b2b2;
  margin-bottom: 5px;
  text-align: center;
  align-self: center; /* 时间居中略微复杂，这里简化处理跟随气泡方向 */
}

.bubble {
  padding: 10px 14px;
  border-radius: 4px;
  font-size: 15px;
  line-height: 1.5;
  word-wrap: break-word;
  position: relative;
}

.bubble.attachment {
  padding: 6px;
  background-color: #fff;
  border-radius: 8px;
}

.image-attachment {
  max-width: 220px;
  max-height: 220px;
  border-radius: 6px;
  display: block;
}

.file-attachment {
  display: flex;
  flex-direction: column;
  gap: 4px;
  text-decoration: none;
  color: #333;
  min-width: 180px;
}

.file-name {
  font-size: 14px;
  font-weight: 600;
}

.file-size {
  font-size: 12px;
  color: #999;
}

.highlight {
  background: #fff1a8;
  border-radius: 2px;
}

/* AI 气泡 (左侧白底) */
.message-item:not(.message-mine) .bubble {
  background-color: #fff;
  color: #333;
  border: 1px solid #e7e7e7;
}

/* 我的气泡 (右侧绿底) */
.message-mine .bubble {
  background-color: #95ec69; /* 微信绿 */
  color: #000;
}

/* 简单的箭头实现 - 可选 */
.message-item:not(.message-mine) .bubble::before {
    content: '';
    position: absolute;
    left: -6px;
    top: 14px;
    width: 0;
    height: 0;
    border-top: 6px solid transparent;
    border-bottom: 6px solid transparent;
    border-right: 6px solid #fff;
}

.message-mine .bubble::after {
    content: '';
    position: absolute;
    right: -6px;
    top: 14px;
    width: 0;
    height: 0;
    border-top: 6px solid transparent;
    border-bottom: 6px solid transparent;
    border-left: 6px solid #95ec69;
}

</style>
