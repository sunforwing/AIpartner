from flask import Blueprint, request, jsonify
from ..services.chat_manager import ChatManager
import logging

api_bp = Blueprint('api', __name__)
chat_manager = ChatManager()

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@api_bp.route('/conversation/new', methods=['POST'])
def create_conversation():
    try:
        conv = chat_manager.create_conversation()
        logger.info(f"Created new conversation: {conv.id}")
        return jsonify({
            "code": 200,
            "message": "success",
            "data": {
                "conversation_id": conv.id,
                "created_at": conv.created_at
            }
        })
    except Exception as e:
        logger.error(f"Error creating conversation: {e}")
        return jsonify({"code": 500, "message": str(e)}), 500

@api_bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        conversation_id = data.get('conversation_id')
        message = data.get('message')

        if not conversation_id or not message:
            return jsonify({"code": 400, "message": "Missing conversation_id or message"}), 400

        try:
            reply_msg = chat_manager.process_message(conversation_id, message)
            
            return jsonify({
                "code": 200,
                "message": "success",
                "data": {
                    "reply": reply_msg['content'],
                    "conversation_id": conversation_id,
                    "timestamp": reply_msg['timestamp']
                }
            })
        except ValueError as e:
             return jsonify({"code": 404, "message": str(e)}), 404
        except RuntimeError as e:
             logger.error("LLM error: %s", e)
             return jsonify({"code": 502, "message": "LLM service error"}), 502

    except Exception as e:
        logger.error(f"Error processing chat: {e}")
        return jsonify({"code": 500, "message": str(e)}), 500

@api_bp.route('/conversation/history/<conversation_id>', methods=['GET'])
def get_history(conversation_id):
    history = chat_manager.get_history(conversation_id)
    if history is not None:
         return jsonify({
            "code": 200,
            "message": "success",
            "data": {
                "history": history
            }
        })
    else:
        return jsonify({"code": 404, "message": "Conversation not found"}), 404

@api_bp.route('/conversation/<conversation_id>', methods=['DELETE'])
def delete_conversation(conversation_id):
    success = chat_manager.delete_conversation(conversation_id)
    if success:
         return jsonify({
            "code": 200,
            "message": "success"
        })
    else:
        return jsonify({"code": 404, "message": "Conversation not found"}), 404


@api_bp.route('/conversation/clear/<conversation_id>', methods=['DELETE'])
def clear_conversation_history(conversation_id):
    success = chat_manager.clear_history(conversation_id)
    if success:
        return jsonify({
            "code": 200,
            "message": "success"
        })
    else:
        return jsonify({"code": 404, "message": "Conversation not found"}), 404
