import { defineStore } from 'pinia'
import { createConversation, sendMessage, getHistory, clearConversationHistory } from '@/api/chat'

const PROFILE_STORAGE_KEY = 'lovechat_profile_v1'
const SETTINGS_STORAGE_KEY = 'lovechat_settings_v1'

const loadStoredJSON = (key, fallback) => {
  try {
    const raw = localStorage.getItem(key)
    if (!raw) return fallback
    return JSON.parse(raw)
  } catch (error) {
    return fallback
  }
}

const saveStoredJSON = (key, value) => {
  try {
    localStorage.setItem(key, JSON.stringify(value))
  } catch (error) {
    // ignore storage errors
  }
}

const defaultAiProfile = {
  name: '小爱',
  avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
  wechatId: 'love_ai_2024',
  region: 'Mars',
  remark: ''
}

const defaultUserProfile = {
  name: '我',
  avatar: 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'
}

const defaultSettings = {
  mute: false,
  pin: true
}

const storedProfile = loadStoredJSON(PROFILE_STORAGE_KEY, {})
const storedSettings = loadStoredJSON(SETTINGS_STORAGE_KEY, {})

export const useChatStore = defineStore('chat', {
  state: () => ({
    conversations: [], // 单一会话：模拟“好友聊天”列表
    currentConversationId: null,
    messages: [],
    isLoading: false,
    aiProfile: {
      ...defaultAiProfile,
      ...(storedProfile.aiProfile || {})
    },
    userProfile: {
      ...defaultUserProfile,
      ...(storedProfile.userProfile || {})
    },
    settings: {
      ...defaultSettings,
      ...(storedSettings || {})
    },
    searchKeyword: ''
  }),
  actions: {
    async createNewConversation() {
      try {
        if (this.currentConversationId) {
          return this.currentConversationId
        }
        const res = await createConversation()
        const conv = {
          id: res.data.conversation_id,
          createdAt: res.data.created_at,
          title: this.aiProfile.name
        }
        this.conversations = [conv]
        this.currentConversationId = conv.id
        
        // 新建会话后，通常后端会因为是新的，没有历史记录，除了欢迎语。
        // 但我们在后端create_conversation里加了欢迎语。
        // 所以我们也要获取一下初始历史记录
        await this.fetchHistory(conv.id)
        
        return conv.id
      } catch (error) {
        console.error('Failed to create conversation', error)
      }
    },
    
    async fetchHistory(conversationId) {
       if (!conversationId) return
       try {
         const res = await getHistory(conversationId)
         this.messages = res.data.history
       } catch (error) {
         console.error('Failed to fetch history', error)
       }
    },

    async sendUserMessage(content) {
      if (!this.currentConversationId) {
        // 如果没有会话ID，先创建一个
        await this.createNewConversation()
      }

      const tempId = Date.now()
      // 乐观更新：先显示用户消息
      const userMsg = {
        role: 'user',
        content: content,
        timestamp: new Date().toISOString(),
        tempId: tempId
      }
      this.messages.push(userMsg)
      this.isLoading = true

      try {
        const res = await sendMessage({
          conversation_id: this.currentConversationId,
          message: content
        })
        
        // 添加 AI 回复
        const aiMsg = {
          role: 'assistant',
          content: res.data.reply,
          timestamp: res.data.timestamp
        }
        this.messages.push(aiMsg)

      } catch (error) {
        console.error('Failed to send message', error)
        // 可以在消息列表中标记该消息发送失败
      } finally {
        this.isLoading = false
      }
    },

    async sendAttachment({ type, url, name, size }) {
      if (!this.currentConversationId) {
        await this.createNewConversation()
      }

      const userMsg = {
        role: 'user',
        content: name || '',
        timestamp: new Date().toISOString(),
        type,
        url,
        name,
        size
      }
      this.messages.push(userMsg)
      this.isLoading = true

      try {
        const placeholder = type === 'image' ? '[图片]' : '[文件]'
        const res = await sendMessage({
          conversation_id: this.currentConversationId,
          message: placeholder
        })
        const aiMsg = {
          role: 'assistant',
          content: res.data.reply,
          timestamp: res.data.timestamp
        }
        this.messages.push(aiMsg)
      } catch (error) {
        console.error('Failed to send attachment', error)
      } finally {
        this.isLoading = false
      }
    },

    setAiProfile(patch) {
      this.aiProfile = { ...this.aiProfile, ...patch }
      saveStoredJSON(PROFILE_STORAGE_KEY, {
        aiProfile: this.aiProfile,
        userProfile: this.userProfile
      })
    },

    setUserProfile(patch) {
      this.userProfile = { ...this.userProfile, ...patch }
      saveStoredJSON(PROFILE_STORAGE_KEY, {
        aiProfile: this.aiProfile,
        userProfile: this.userProfile
      })
    },

    setSettings(patch) {
      this.settings = { ...this.settings, ...patch }
      saveStoredJSON(SETTINGS_STORAGE_KEY, this.settings)
    },

    setSearchKeyword(keyword) {
      this.searchKeyword = keyword
    },

    async clearHistory() {
      if (!this.currentConversationId) return
      try {
        await clearConversationHistory(this.currentConversationId)
        this.messages = []
      } catch (error) {
        console.error('Failed to clear history', error)
      }
    },

    clearCurrentMessages() {
        this.messages = []
    }
  }
})
