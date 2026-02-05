<template>
  <div class="chat-input-wrapper">
    <!-- Input Bar -->
    <div class="input-bar">
      <!-- Voice Icon (Left) -->
      <div class="icon-btn" @click="showToast('语音输入未接入')">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none">
           <path d="M12 14c1.66 0 3-1.34 3-3V5c0-1.66-1.34-3-3-3S9 3.34 9 5v6c0 1.66 1.34 3 3 3z" stroke="#333" stroke-width="1.5"/>
           <path d="M19 10v1a7 7 0 0 1-14 0v-1M12 18.5V22" stroke="#333" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </div>

      <!-- Input Field -->
      <div class="input-container">
        <input 
            v-model="inputContent"
            type="text" 
            class="main-input"
            @keydown.enter.prevent="handleSend"
            @focus="onInputFocus" 
        />
      </div>

      <!-- Emoji Icon -->
      <div class="icon-btn" @click="toggleEmoji">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none">
           <circle cx="12" cy="12" r="9" stroke="#333" stroke-width="1.5"/>
           <path d="M8 15s1.5 2 4 2 4-2 4-2" stroke="#333" stroke-width="1.5" stroke-linecap="round"/>
           <circle cx="9" cy="9" r="1" fill="#333"/>
           <circle cx="15" cy="9" r="1" fill="#333"/>
        </svg>
      </div>

      <!-- Plus / Send Button -->
      <!-- Input has content -> Show Send (Green Btn) -->
      <div v-if="inputContent.trim()" class="send-btn-container" @click="handleSend">
         <button class="mini-send-btn" :disabled="isLoading">发送</button>
      </div>
      <!-- Input empty -> Show Plus Icon -->
      <div v-else class="icon-btn" @click="togglePanel">
         <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
            <circle cx="14" cy="14" r="13" stroke="#333" stroke-width="1.5"/>
            <path d="M14 7v14M7 14h14" stroke="#333" stroke-width="1.5" stroke-linecap="round"/>
         </svg>
      </div>
    </div>

    <!-- Hidden File Inputs -->
    <input ref="imageInput" type="file" accept="image/*" class="hidden-input" @change="handleImageSelected" />
    <input ref="fileInput" type="file" class="hidden-input" @change="handleFileSelected" />

    <!-- Emoji Panel -->
    <div class="emoji-panel" v-show="showEmoji">
        <div class="emoji-grid">
            <div 
                v-for="(emoji, index) in emojiList" 
                :key="index" 
                class="emoji-item"
                @click="addEmoji(emoji)"
            >
                {{ emoji }}
            </div>
        </div>
    </div>

    <!-- Action Panel (Bottom) -->
    <div class="action-panel" v-show="showPanel">
       <div class="panel-page">
          <div class="panel-item" @click="openImagePicker">
             <div class="panel-icon icon-photo">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                   <rect x="3" y="3" width="18" height="18" rx="2" stroke="#666" stroke-width="1.5"/>
                   <circle cx="8.5" cy="8.5" r="1.5" fill="#666"/>
                   <path d="M21 15l-5-5L5 21" stroke="#666" stroke-width="1.5" stroke-linejoin="round"/>
                </svg>
             </div>
             <div class="panel-label">照片</div>
          </div>
          
          <div class="panel-item" @click="showToast('拍摄功能未接入')">
             <div class="panel-icon icon-camera">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                    <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z" stroke="#666" stroke-width="1.5"/>
                    <circle cx="12" cy="13" r="4" stroke="#666" stroke-width="1.5"/>
                </svg>
             </div>
             <div class="panel-label">拍摄</div>
          </div>

          <div class="panel-item" @click="showToast('视频通话模拟')">
             <div class="panel-icon icon-video">
                 <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                    <path d="M23 7l-7 5 7 5V7z" fill="#666"/>
                    <rect x="1" y="5" width="15" height="14" rx="2" stroke="#666" stroke-width="1.5"/>
                 </svg>
             </div>
             <div class="panel-label">视频通话</div>
          </div>

          <div class="panel-item" @click="showToast('位置')">
             <div class="panel-icon icon-location">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                   <path d="M12 21s-8-6.13-8-12a8 8 0 0 1 16 0c0 5.87-8 12-8 12z" stroke="#666" stroke-width="1.5"/>
                   <circle cx="12" cy="9" r="2.5" stroke="#666" stroke-width="1.5"/>
                </svg>
             </div>
             <div class="panel-label">位置</div>
          </div>

          <div class="panel-item" @click="showToast('红包')">
             <div class="panel-icon icon-redpacket">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                   <rect x="4" y="2" width="16" height="20" rx="1" stroke="#666" stroke-width="1.5"/>
                   <circle cx="12" cy="8" r="3" stroke="#666" stroke-width="1.5"/>
                </svg>
             </div>
             <div class="panel-label">红包</div>
          </div>

          <div class="panel-item" @click="showToast('转账')">
             <div class="panel-icon icon-transfer">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                  <path d="M7 16V4m0 0L3 8m4-4l4 4m6 0v12m0 0l4-4m-4 4l-4-4" stroke="#666" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
             </div>
             <div class="panel-label">转账</div>
          </div>

           <div class="panel-item" @click="showToast('礼物')">
             <div class="panel-icon icon-file">
                 <!-- 礼物暂用文件图标代替，或者用File Picker -->
                 <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                    <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z" stroke="#666" stroke-width="1.5"/>
                    <polyline points="13 2 13 9 20 9" stroke="#666" stroke-width="1.5"/>
                 </svg>
             </div>
             <div class="panel-label">礼物</div>
          </div>
          
           <div class="panel-item" @click="openFilePicker">
             <div class="panel-icon icon-fav">
                 <!-- 收藏图标充当文件 -->
                 <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                     <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" stroke="#666" stroke-width="1.5"/>
                     <path d="M14 2v6h6" stroke="#666" stroke-width="1.5"/>
                     <line x1="16" y1="13" x2="8" y2="13" stroke="#666" stroke-width="1.5"/>
                     <line x1="16" y1="17" x2="8" y2="17" stroke="#666" stroke-width="1.5"/>
                     <line x1="10" y1="9" x2="8" y2="9" stroke="#666" stroke-width="1.5"/>
                 </svg>
             </div>
             <div class="panel-label">文件</div>
          </div>
       </div>
    </div>
    
    <div v-if="toastMsg" class="toast">{{ toastMsg }}</div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useChatStore } from '@/stores/chat'
import { storeToRefs } from 'pinia'

const store = useChatStore()
const { isLoading } = storeToRefs(store)
const inputContent = ref('')
const imageInput = ref(null)
const fileInput = ref(null)
const showPanel = ref(false)
const showEmoji = ref(false)
const toastMsg = ref('')

const emojiList = [
    '😀','😁','😂','🤣','😃','😄','😅','😆','😉','😊','😋','😎',
    '😍','😘','🥰','😗','😙','😚','🙂','🤗','🤩','🤔','🤨','😐',
    '😑','😶','🙄','😏','😣','😥','😮','🤐','😯','😪','😫','😴',
    '😌','😛','😜','😝','🤤','😒','😓','😔','😕','🙃','🤑','😲',
    '☹️','🙁','😖','😞','😟','😤','😢','😭','😦','😧','😨','😩',
    '🤯','😬','😰','😱','🥵','🥶','😳','🤪','😵','😡','😠','🤬',
    '😷','🤒','🤕','🤢','🤮','🤧','😇','🤠','🤡','🥳','🥴','🥺',
    '🤥','🤫','🤭','🧐','🤓','😈','👿','👹','👺','💀','👻','👽',
    '🤖','💩','😺','😸','😹','😻','😼','😽','🙀','😿','😾',
    '👍','👎','✊','👊','🤛','🤜','🤞','✌️','🤟','🤘','👌','🤏',
    '👈','👉','👆','👇','☝️','✋','🤚','🖐','🖖','👋','🤙','💪',
    '🖕','✍️','🙏','🦶','🦵','👂','👃','🧠','🦷','🦴','👀','👁',
    '💋','👄','👅'
]

const handleSend = () => {
    const content = inputContent.value.trim()
    if (!content) return 
    if (isLoading.value) return

    store.sendUserMessage(content)
    inputContent.value = ''
    showPanel.value = false 
    showEmoji.value = false
}

const togglePanel = () => {
    // 切换更多面板，如果有表情面板打开，则切换显示
    if (showEmoji.value) {
        showEmoji.value = false
        showPanel.value = true
    } else {
        showPanel.value = !showPanel.value
    }
}

const toggleEmoji = () => {
    // 切换表情面板
    if (showPanel.value) {
        showPanel.value = false
        showEmoji.value = true
    } else {
        showEmoji.value = !showEmoji.value
    }
}

const addEmoji = (emoji) => {
    inputContent.value += emoji
}

const onInputFocus = () => {
    showPanel.value = false
    showEmoji.value = false
}

const openImagePicker = () => {
    if (isLoading.value) return
    if (imageInput.value) imageInput.value.click()
}

const openFilePicker = () => {
    if (isLoading.value) return
    if (fileInput.value) fileInput.value.click()
}

const handleImageSelected = (e) => {
    const file = e.target.files && e.target.files[0]
    if (!file) return
    const url = URL.createObjectURL(file)
    store.sendAttachment({ type: 'image', url, name: file.name, size: file.size })
    e.target.value = ''
    showPanel.value = false
}

const handleFileSelected = (e) => {
    const file = e.target.files && e.target.files[0]
    if (!file) return
    const url = URL.createObjectURL(file)
    store.sendAttachment({ type: 'file', url, name: file.name, size: file.size })
    e.target.value = ''
    showPanel.value = false
}

const showToast = (msg) => {
    toastMsg.value = msg
    setTimeout(()=> toastMsg.value = '', 1500)
}
</script>

<style scoped>
.chat-input-wrapper {
  background-color: #f7f7f7;
  border-top: 1px solid #dcdcdc;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
}

.input-bar {
  display: flex;
  align-items: center;
  padding: 10px; /* 增加高度 */
  gap: 10px;
  min-height: 56px; /* 至少这么高 */
}

.icon-btn {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.input-container {
  flex: 1;
  background: #fff;
  border-radius: 6px;
  display: flex;
  align-items: center;
  padding: 8px 10px;
}

.main-input {
  width: 100%;
  border: none;
  background: transparent;
  font-size: 16px; /* 更大的字号 */
  outline: none;
  font-family: inherit;
  padding: 0;
}

.send-btn-container {
  display: flex;
  align-items: center;
}

.mini-send-btn {
  background-color: #07c160;
  color: #fff;
  border: none;
  font-size: 14px;
  padding: 6px 12px;
  border-radius: 4px;
  cursor: pointer;
}
.mini-send-btn:disabled {
  opacity: 0.6;
}

.hidden-input {
  display: none;
}

/* Panel */
.action-panel {
  height: 250px;
  background: #f7f7f7;
  border-top: 1px solid #eee;
  padding-top: 20px;
  overflow-y: auto;
}

.panel-page {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  padding: 0 20px;
}

.panel-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}

.panel-icon {
  width: 60px;
  height: 60px;
  background: #fff;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.panel-icon:active {
    background: #e0e0e0;
}

.panel-label {
  font-size: 12px;
  color: #666;
}

.toast {
  position: absolute;
  left: 50%;
  top: 50%; /* Center in input area roughly */
  transform: translate(-50%, -50%);
  background: rgba(0,0,0,0.7);
  color: #fff;
  padding: 6px 14px;
  border-radius: 4px;
  font-size: 12px;
  z-index: 10;
}

/* Emoji Panel */
.emoji-panel {
  height: 250px;
  background: #f7f7f7;
  border-top: 1px solid #eee;
  padding: 10px;
  overflow-y: auto;
}

.emoji-grid {
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 10px;
    padding: 10px;
}

.emoji-item {
    font-size: 24px;
    text-align: center;
    cursor: pointer;
    user-select: none;
    line-height: 1.2;
}

.emoji-item:active {
    background-color: #e0e0e0;
    border-radius: 4px;
}
</style>
