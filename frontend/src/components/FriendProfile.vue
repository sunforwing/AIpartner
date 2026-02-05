<template>
  <div class="friend-profile">
    <div v-if="activeSection" class="section-view">
      <div class="fp-nav">
        <div class="fp-back" @click="activeSection = ''">
          <svg width="12" height="20" viewBox="0 0 12 20" fill="none">
            <path d="M10 2L2 10L10 18" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="section-title">{{ sectionTitle }}</div>
        <div class="fp-more"></div>
      </div>

      <div class="section-content">
        <template v-if="activeSection === 'permission'">
          <div class="section-card">
            <div class="section-row">
              <span>不让他看朋友圈</span>
              <label class="switch">
                <input type="checkbox" v-model="permissionState.hideMoments" />
                <span class="slider"></span>
              </label>
            </div>
            <div class="section-row">
              <span>不看他朋友圈</span>
              <label class="switch">
                <input type="checkbox" v-model="permissionState.blockMoments" />
                <span class="slider"></span>
              </label>
            </div>
          </div>
          <div class="section-hint">仅前端演示，刷新后重置</div>
        </template>

        <template v-else-if="activeSection === 'moments'">
          <div class="moments-grid">
            <div class="moment-pic" v-for="n in 6" :key="n"></div>
          </div>
          <div class="section-hint">朋友圈内容为占位展示</div>
        </template>

        <template v-else-if="activeSection === 'more'">
          <div class="section-card">
            <div class="section-row">
              <span>个性签名</span>
              <span class="row-value">今天也要开心</span>
            </div>
            <div class="section-row">
              <span>生日</span>
              <span class="row-value">04-20</span>
            </div>
            <div class="section-row">
              <span>职业</span>
              <span class="row-value">设计师</span>
            </div>
          </div>
          <div class="section-hint">可扩展为真实资料</div>
        </template>
      </div>
    </div>

    <template v-else>
      <!-- Header -->
      <div class="fp-nav">
        <div class="fp-back" @click="$emit('back')">
          <svg width="12" height="20" viewBox="0 0 12 20" fill="none">
            <path d="M10 2L2 10L10 18" stroke="#000" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="fp-more">
          <svg width="24" height="6" viewBox="0 0 24 6" fill="none">
             <circle cx="3" cy="3" r="2" fill="#333"/>
             <circle cx="12" cy="3" r="2" fill="#333"/>
             <circle cx="21" cy="3" r="2" fill="#333"/>
          </svg>
        </div>
      </div>

      <div class="content-scroll">
      <!-- User Info Card -->
      <div class="user-info-card">
        <img :src="aiProfile.avatar" class="u-avatar" />
        <div class="u-details">
          <div class="u-main-name">
            {{ displayTitle }}
            <span class="gender-icon">
              <!-- Female Icon -->
              <svg width="14" height="14" viewBox="0 0 24 24" fill="#ff6b81">
                <path d="M12 2C9.24 2 7 4.24 7 7C7 9.76 9.24 12 12 12C14.76 12 17 9.76 17 7C17 4.24 14.76 2 12 2ZM12 14C9.33 14 4 15.34 4 18V20H20V18C20 15.34 14.67 14 12 14Z" fill="none"/> 
                <!-- Simple circle cross for female symbol -->
                <path d="M12 4a4 4 0 1 1 0 8 4 4 0 0 1 0-8zm0 10c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z" fill="none"/> <!-- Material Icon placeholder logic -->
                <path d="M12 2C9.243 2 7 4.243 7 7c0 2.757 2.243 5 5 5s5-2.243 5-5c0-2.757-2.243-5-5-5zM12 14c-2.03 0-5.775 1.25-6.84 3H5v2h14v-2h-.16C17.775 15.25 14.03 14 12 14z" fill="#F44336" style="display:none"/>
                <!-- Real simple female symbol -->
                <path d="M12 2C9.24 2 7 4.24 7 7C7 9.3 8.52 11.23 10.5 11.8V15H8V17H10.5V22H13.5V17H16V15H13.5V11.8C15.48 11.23 17 9.3 17 7C17 4.24 14.76 2 12 2ZM12 4C13.66 4 15 5.34 15 7C15 8.66 13.66 10 12 10C10.34 10 9 8.66 9 7C9 5.34 10.34 4 12 4Z" fill="#ff4d4f"/>
              </svg>
            </span>
          </div>
          <div class="u-sub" v-if="aiProfile.remark">
            昵称：{{ aiProfile.name }}
          </div>
          <div class="u-sub">
            微信号：{{ aiProfile.wechatId || 'wx_123456' }}
          </div>
          <div class="u-sub">
            地区：{{ aiProfile.region || '未知区域' }}
          </div>
        </div>
      </div>

      <div class="divider-space"></div>

      <!-- Action Group 1 -->
      <div class="action-list">
        <div class="action-item" @click="openRemarkEdit">
          <span class="label">设置备注和标签</span>
          <svg class="arrow" width="16" height="16" viewBox="0 0 24 24">
             <path d="M10 6L8.59 7.41L13.17 12L8.59 16.59L10 18L16 12L10 6Z" fill="#ccc"/>
          </svg>
        </div>
        <div class="action-item" @click="activeSection = 'permission'">
          <span class="label">朋友权限</span>
          <svg class="arrow" width="16" height="16" viewBox="0 0 24 24">
             <path d="M10 6L8.59 7.41L13.17 12L8.59 16.59L10 18L16 12L10 6Z" fill="#ccc"/>
          </svg>
        </div>
      </div>

      <div class="divider-space"></div>

      <!-- Action Group 2 -->
      <div class="action-list">
        <div class="action-item" @click="activeSection = 'moments'">
          <span class="label">朋友圈</span>
          <div class="moments-preview">
            <div class="m-pic" style="background: #eee;"></div>
            <div class="m-pic" style="background: #ddd;"></div>
          </div>
          <svg class="arrow" width="16" height="16" viewBox="0 0 24 24">
             <path d="M10 6L8.59 7.41L13.17 12L8.59 16.59L10 18L16 12L10 6Z" fill="#ccc"/>
          </svg>
        </div>
        <div class="action-item" @click="activeSection = 'more'">
          <span class="label">更多信息</span>
           <svg class="arrow" width="16" height="16" viewBox="0 0 24 24">
             <path d="M10 6L8.59 7.41L13.17 12L8.59 16.59L10 18L16 12L10 6Z" fill="#ccc"/>
          </svg>
        </div>
      </div>

      <div class="divider-space"></div>
      
      <div class="bottom-actions-container">
        <div class="action-btn-row" @click="$emit('to-chat')">
            <svg style="margin-right:6px" width="20" height="20" viewBox="0 0 24 24" fill="#576b95"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z" fill="none" stroke="#576b95" stroke-width="2"/></svg>
            <span>发消息</span>
        </div>
         <div class="action-btn-row" style="border-top: 1px solid #eee;" @click="showToast('暂不支持音视频')">
            <svg style="margin-right:6px" width="20" height="20" viewBox="0 0 24 24" fill="#576b95"><path d="M20 15.5c-1.25 0-2.45-.2-3.57-.57-.35-.11-.74-.03-1.02.24l-2.2 2.2c-2.83-1.44-5.15-3.75-6.59-6.59l2.2-2.21c.28-.26.36-.65.25-1C8.7 6.45 8.5 5.25 8.5 4c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1 9.39 9.39 0 0 0 3.94 13.94c.15.15.33.24.51.24h3.5c.55 0 1-.45 1-1zM21 4h-3v3h-2V4h-3V2h3V-1h2v3h3z" fill="none" stroke="#576b95" stroke-width="2"/></svg>
            <span>音视频通话</span>
        </div>
      </div>
    
      </div>
    </template>

    <!-- Edit Remark Modal -->
    <div v-if="showRemarkEdit" class="modal-mask" @click.self="showRemarkEdit=false">
       <div class="modal-box">
         <div class="modal-title">设置备注</div>
         <div class="modal-input-wrapper">
             <input v-model="tempRemark" ref="remarkInput" class="modal-input" placeholder="添加备注名"/>
         </div>
         <div class="modal-btns">
           <div class="m-btn cancel" @click="showRemarkEdit = false">取消</div>
           <div class="m-btn confirm" @click="saveRemark">确定</div>
         </div>
       </div>
    </div>
    <div v-if="toastMessage" class="toast">{{ toastMessage }}</div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useChatStore } from '@/stores/chat'

const emit = defineEmits(['back', 'to-chat'])

const store = useChatStore()
const { aiProfile } = storeToRefs(store)

const showRemarkEdit = ref(false)
const tempRemark = ref('')
const activeSection = ref('')
const toastMessage = ref('')
const permissionState = ref({
  hideMoments: false,
  blockMoments: false
})

const displayTitle = computed(() => {
    return aiProfile.value.remark || aiProfile.value.name
})

const sectionTitle = computed(() => {
  if (activeSection.value === 'permission') return '朋友权限'
  if (activeSection.value === 'moments') return '朋友圈'
  if (activeSection.value === 'more') return '更多信息'
  return ''
})

const openRemarkEdit = () => {
    tempRemark.value = aiProfile.value.remark || ''
    showRemarkEdit.value = true
}

const saveRemark = () => {
  store.setAiProfile({ remark: tempRemark.value })
  showRemarkEdit.value = false
}

const showToast = (msg) => {
  toastMessage.value = msg
  setTimeout(() => {
    toastMessage.value = ''
  }, 1200)
}
</script>

<style scoped>
.friend-profile {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: white;
  z-index: 10;
  display: flex;
  flex-direction: column;
}

.fp-nav {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
  background: white;
  flex-shrink: 0;
}

.fp-back {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.fp-more {
  cursor: pointer;
}

.content-scroll {
  flex: 1;
  overflow-y: auto;
  background-color: #f7f7f7;
}

.user-info-card {
  padding: 30px 20px 40px;
  display: flex;
  gap: 20px;
  background: white;
  align-items: flex-start;
}

.u-avatar {
  width: 64px;
  height: 64px;
  border-radius: 8px;
  object-fit: cover;
  flex-shrink: 0;
}

.u-details {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.u-main-name {
  font-size: 22px;
  font-weight: 600;
  color: #000;
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 2px;
}

.u-sub {
  font-size: 14px;
  color: #7f7f7f;
}

.gender-icon {
  display: inline-flex;
  align-items: center;
}

.divider-space {
  height: 8px;
  background: #f7f7f7;
}

.action-list {
  background: white;
}

.action-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  cursor: pointer;
  border-bottom: 1px solid #f0f0f0;
}

.action-item:active {
  background-color: #f0f0f0;
}

.action-item:last-child {
  border-bottom: none;
}

.label {
  font-size: 16px;
  color: #111;
  flex: 1;
}

.moments-preview {
  display: flex;
  gap: 6px;
  margin-right: 10px;
}
.m-pic {
  width: 32px;
  height: 32px;
  border-radius: 4px;
}

.bottom-actions-container {
    background: white;
    margin-top: 0;
}

.action-btn-row {
    height: 56px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #576b95;
    font-size: 17px;
    font-weight: 600;
    cursor: pointer;
}
.action-btn-row:active {
    background-color: #f5f5f5;
}

/* Modal */
.modal-mask {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.4);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 200;
}

.modal-box {
    width: 300px;
    background: white;
    border-radius: 8px;
    padding-top: 20px;
}

.modal-title {
    text-align: center;
    font-size: 17px;
    font-weight: 600;
    margin-bottom: 20px;
    color: #000;
}

.modal-input-wrapper {
    padding: 0 24px;
    margin-bottom: 20px;
}

.modal-input {
    width: 100%;
    font-size: 16px;
    padding: 8px 0;
    border: none;
    border-bottom: 1px solid #ddd; 
    outline: none;
    caret-color: #07c160;
}

.modal-input:focus {
    border-bottom: 1px solid #07c160;
}

.modal-btns {
    display: flex;
    border-top: 1px solid #eee;
}

.m-btn {
    flex: 1;
    height: 56px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
    cursor: pointer;
}

.m-btn.cancel {
    color: #111;
    border-right: 1px solid #eee;
}

.m-btn.confirm {
    color: #576b95;
    font-weight: 600;
}

.m-btn:active {
    background-color: #f5f5f5;
}

.section-view {
  position: absolute;
  inset: 0;
  background: #f7f7f7;
  z-index: 20;
  display: flex;
  flex-direction: column;
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
}

.section-content {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
}

.section-card {
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid #f0f0f0;
}

.section-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 16px;
  border-bottom: 1px solid #f0f0f0;
  font-size: 14px;
  color: #333;
}

.section-row:last-child {
  border-bottom: none;
}

.row-value {
  color: #999;
  font-size: 13px;
}

.section-hint {
  margin-top: 10px;
  font-size: 12px;
  color: #999;
}

.moments-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}

.moment-pic {
  width: 100%;
  padding-bottom: 100%;
  border-radius: 6px;
  background: #e9e9e9;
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

.toast {
  position: absolute;
  left: 50%;
  bottom: 80px;
  transform: translateX(-50%);
  background: rgba(0, 0, 0, 0.75);
  color: #fff;
  font-size: 13px;
  padding: 6px 12px;
  border-radius: 16px;
  z-index: 300;
}
</style>