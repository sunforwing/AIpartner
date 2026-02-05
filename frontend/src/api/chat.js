import request from './request'

// 创建新会话
export function createConversation() {
  return request({
    url: '/conversation/new',
    method: 'post'
  })
}

// 发送消息
export function sendMessage(data) {
  return request({
    url: '/chat',
    method: 'post',
    data
  })
}

// 获取历史记录
export function getHistory(conversationId) {
  return request({
    url: `/conversation/history/${conversationId}`,
    method: 'get'
  })
}

// 删除会话
export function deleteConversation(conversationId) {
  return request({
    url: `/conversation/${conversationId}`,
    method: 'delete'
  })
}

// 清空聊天记录
export function clearConversationHistory(conversationId) {
  return request({
    url: `/conversation/clear/${conversationId}`,
    method: 'delete'
  })
}
