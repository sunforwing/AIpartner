from pathlib import Path
from ..models.data_models import Conversation, Message
from .llm_client import call_llm_sync

class ChatManager:
    def __init__(self):
        # 内存存储：{conversation_id: Conversation对象}
        self.conversations = {}
        # 配置：最大历史记录保留数（20轮=40条消息）
        self.max_history = 40
        self.system_prompt = self._load_system_prompt()

    def create_conversation(self):
        """创建新会话"""
        conv = Conversation()
        # 预置一条欢迎消息
        welcome_msg = Message("assistant", "你好呀！我是youmi")
        conv.messages.append(welcome_msg.__dict__)
        self.conversations[conv.id] = conv
        return conv

    def get_history(self, conversation_id):
        """获取历史记录"""
        if conversation_id in self.conversations:
            return self.conversations[conversation_id].messages
        return None

    def delete_conversation(self, conversation_id):
        """删除会话"""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
            return True
        return False

    def clear_history(self, conversation_id):
        """清空会话历史"""
        if conversation_id in self.conversations:
            self.conversations[conversation_id].messages = []
            return True
        return False

    def _load_system_prompt(self):
        prompt_path = Path(__file__).resolve().parent.parent / "prompts" / "system_prompt.txt"
        if prompt_path.exists():
            return prompt_path.read_text(encoding="utf-8")
        return "你是一个温柔、自然的聊天对象。"

    def _build_messages(self, history):
        """将历史对话组装为 LLM 消息列表。"""
        messages = [{"role": "system", "content": self.system_prompt}]

        # 取最近 max_history 条消息
        for item in history[-self.max_history:]:
            role = item.get("role")
            content = item.get("content")
            if role and content:
                messages.append({"role": role, "content": content})

        return messages

    def generate_reply(self, history):
        """调用真实 LLM 生成回复。"""
        messages = self._build_messages(history)
        return call_llm_sync(messages, max_tokens=512, temperature=0.7)

    def process_message(self, conversation_id, user_message_content):
        """处理用户消息"""
        if conversation_id not in self.conversations:
            # 如果会话不存在，隐式创建一个（或者返回错误，这里选择宽容策略）
            # 但按API设计最好返回错误，这里为了Demo方便，如果找不到就抛错
            raise ValueError("Conversation not found")

        conv = self.conversations[conversation_id]
        
        # 1. 记录用户消息
        user_msg = Message("user", user_message_content)
        conv.messages.append(user_msg.__dict__)

        # 2. 准备上下文 (取最近 N 条)
        context = conv.messages[-self.max_history:]

        # 3. 生成 AI 回复
        reply_content = self.generate_reply(context)
        
        # 4. 记录 AI 消息
        ai_msg = Message("assistant", reply_content)
        conv.messages.append(ai_msg.__dict__)
        
        # 5. 维护历史记录长度 (可选，防止无限增长)
        if len(conv.messages) > 200:
            conv.messages = conv.messages[-self.max_history:]

        return ai_msg.__dict__
