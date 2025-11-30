from flask import Blueprint, request, jsonify, g
from services.qa_service import answer_question, generate_suggested_questions, extract_context_from_identification
from bson import ObjectId
from datetime import datetime

qa_bp = Blueprint('qa', __name__)

def get_db():
    """Get database from Flask g object"""
    return g.db

@qa_bp.route('/qa', methods=['POST'])
def ask_question():
    """
    Answer a question about a plant
    
    Request body:
        {
            "identification_id": "mongodb_object_id",
            "question": "What are the medicinal uses?"
        }
    
    Returns:
        Answer with metadata
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'No data provided'
            }), 400
        
        identification_id = data.get('identification_id')
        question = data.get('question')
        
        # Validate inputs
        if not identification_id:
            return jsonify({
                'success': False,
                'error': 'identification_id is required'
            }), 400
        
        if not question or len(question.strip()) == 0:
            return jsonify({
                'success': False,
                'error': 'question is required'
            }), 400
        
        # Get database
        db = get_db()
        
        # Retrieve identification from database
        identification = db.identifications.find_one(
            {'_id': ObjectId(identification_id)}
        )
        
        if not identification:
            return jsonify({
                'success': False,
                'error': 'Identification not found'
            }), 404
        
        # Extract context
        context = extract_context_from_identification(identification)
        
        # Generate answer
        result = answer_question(question, context)
        
        if not result['success']:
            return jsonify(result), 500
        
        # Prepare chat message
        chat_entry = {
            'role': 'user',
            'message': question,
            'timestamp': datetime.utcnow()
        }
        
        assistant_entry = {
            'role': 'assistant',
            'message': result['answer'],
            'timestamp': datetime.utcnow(),
            'model': result.get('model', 'unknown')
        }
        
        # Save to chat history
        chat_doc = db.chat_history.find_one({
            'identification_id': ObjectId(identification_id)
        })
        
        if chat_doc:
            # Update existing chat
            db.chat_history.update_one(
                {'_id': chat_doc['_id']},
                {
                    '$push': {
                        'conversation': {
                            '$each': [chat_entry, assistant_entry]
                        }
                    },
                    '$set': {
                        'last_updated': datetime.utcnow()
                    }
                }
            )
            chat_id = str(chat_doc['_id'])
        else:
            # Create new chat
            new_chat = {
                'identification_id': ObjectId(identification_id),
                'plant_name': identification.get('plant_name'),
                'conversation': [chat_entry, assistant_entry],
                'created_at': datetime.utcnow(),
                'last_updated': datetime.utcnow()
            }
            result_insert = db.chat_history.insert_one(new_chat)
            chat_id = str(result_insert.inserted_id)
        
        # Return response
        return jsonify({
            'success': True,
            'answer': result['answer'],
            'question': question,
            'chat_id': chat_id,
            'plant_name': context['plant_name'],
            'timestamp': datetime.utcnow().isoformat()
        }), 200
        
    except Exception as e:
        print(f"❌ Error in Q&A endpoint: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@qa_bp.route('/chat/<identification_id>', methods=['GET'])
def get_chat_history(identification_id):
    """
    Get chat history for a specific identification
    
    Args:
        identification_id: MongoDB ObjectId
        
    Returns:
        Complete chat conversation
    """
    try:
        db = get_db()
        
        # Find chat history
        chat = db.chat_history.find_one({
            'identification_id': ObjectId(identification_id)
        })
        
        if not chat:
            return jsonify({
                'success': True,
                'chat_exists': False,
                'conversation': []
            }), 200
        
        # Convert ObjectIds and datetimes
        chat['_id'] = str(chat['_id'])
        chat['identification_id'] = str(chat['identification_id'])
        
        for message in chat['conversation']:
            if message.get('timestamp'):
                message['timestamp'] = message['timestamp'].isoformat()
        
        if chat.get('created_at'):
            chat['created_at'] = chat['created_at'].isoformat()
        if chat.get('last_updated'):
            chat['last_updated'] = chat['last_updated'].isoformat()
        
        return jsonify({
            'success': True,
            'chat_exists': True,
            'chat': chat
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving chat: {str(e)}'
        }), 500

@qa_bp.route('/suggested-questions/<identification_id>', methods=['GET'])
def get_suggested_questions(identification_id):
    """
    Get suggested questions for a plant
    
    Args:
        identification_id: MongoDB ObjectId
        
    Returns:
        List of suggested questions
    """
    try:
        db = get_db()
        
        # Get identification
        identification = db.identifications.find_one(
            {'_id': ObjectId(identification_id)}
        )
        
        if not identification:
            return jsonify({
                'success': False,
                'error': 'Identification not found'
            }), 404
        
        # Extract context
        context = extract_context_from_identification(identification)
        plant_name = context['plant_name']
        
        # Generate questions
        questions = generate_suggested_questions(plant_name, context)
        
        return jsonify({
            'success': True,
            'plant_name': plant_name,
            'questions': questions
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error generating questions: {str(e)}'
        }), 500
