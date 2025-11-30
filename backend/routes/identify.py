from flask import Blueprint, request, jsonify, g
from services.ml_service import predict_plant, get_model_info
from services.info_service import get_plant_info, format_classification_for_display
from services.storage_service import save_image_to_gridfs
from utils.validators import validate_image_file
from utils.image_processor import validate_image_content, get_image_info
from datetime import datetime
from bson import ObjectId
import time

identify_bp = Blueprint('identify', __name__)

def get_db():
    """Get database from Flask g object"""
    return g.db

@identify_bp.route('/identify', methods=['POST'])
def identify_plant():
    """
    Complete identification workflow:
    1. Validate and process image
    2. Identify plant using ML model
    3. Scrape Wikipedia information
    4. Save image to GridFS
    5. Store all data in MongoDB
    6. Return complete plant profile
    """
    start_time = time.time()
    
    # Check if image file is present
    if 'image' not in request.files:
        return jsonify({
            'success': False,
            'error': 'No image file provided',
            'code': 'MISSING_FILE'
        }), 400
    
    file = request.files['image']
    
    # Validate file
    is_valid, error_msg = validate_image_file(file)
    if not is_valid:
        return jsonify({
            'success': False,
            'error': error_msg,
            'code': 'INVALID_FILE'
        }), 400
    
    # Validate image content
    is_valid_image, error_msg = validate_image_content(file)
    if not is_valid_image:
        return jsonify({
            'success': False,
            'error': error_msg,
            'code': 'INVALID_IMAGE'
        }), 400
    
    # Get image info
    image_info = get_image_info(file)
    
    # Step 1: Make ML prediction
    print("🧠 Step 1: Identifying plant...")
    file.seek(0)  # Reset file pointer
    prediction_result = predict_plant(file)
    
    if not prediction_result['success']:
        return jsonify({
            'success': False,
            'error': prediction_result.get('error', 'Prediction failed'),
            'code': 'PREDICTION_ERROR'
        }), 500
    
    plant_name = prediction_result['plant_name']
    confidence = prediction_result['confidence']
    
    # Step 2: Scrape comprehensive information
    print("📚 Step 2: Fetching comprehensive information...")
    from services.info_service import get_comprehensive_plant_info, format_for_display

    comprehensive_info = get_comprehensive_plant_info(plant_name)
    formatted_info = format_for_display(comprehensive_info)

    
    # Step 3: Save image to GridFS
    print("💾 Step 3: Saving image to database...")
    file.seek(0)  # Reset file pointer
    
    try:
        image_id = save_image_to_gridfs(
            file,
            metadata={
                'plant_name': plant_name,
                'confidence': confidence,
                'uploaded_at': datetime.utcnow()
            }
        )
    except Exception as e:
        print(f"⚠️ Warning: Could not save image to GridFS: {str(e)}")
        image_id = None
    
    # Step 4: Prepare document for MongoDB
    identification_doc = {
        'plant_name': plant_name,
        'confidence_score': confidence,
        'alternatives': prediction_result['alternatives'],
        'image_id': image_id,
        'image_url': f'/api/image/{str(image_id)}' if image_id else None,
        'image_info': image_info,
        'comprehensive_info': comprehensive_info,  # Store full comprehensive data
        'formatted_info': formatted_info,  # Store formatted version
        'identified_at': datetime.utcnow(),
        'is_favorite': False,
        'tags': [],
        'notes': ''
    }

    
    # Step 5: Save to MongoDB
    print("🗄️ Step 4: Storing identification in database...")
    try:
        db = get_db()
        result = db.identifications.insert_one(identification_doc)
        identification_id = str(result.inserted_id)
        print(f"✅ Saved to MongoDB with ID: {identification_id}")
    except Exception as e:
        print(f"⚠️ Warning: Could not save to MongoDB: {str(e)}")
        import traceback
        traceback.print_exc()
        identification_id = None
    
    # Calculate processing time
    processing_time = round(time.time() - start_time, 3)
    
    # Prepare response
    response = {
        'success': True,
        'identification_id': identification_id,
        'plant_name': plant_name,
        'confidence': confidence,
        'confidence_percentage': f"{confidence * 100:.2f}%",
        'alternatives': prediction_result['alternatives'],
        'image_url': f'/api/image/{str(image_id)}' if image_id else None,
        'plant_info': formatted_info,  # Send formatted comprehensive info
        'processing_time_seconds': processing_time,
        'timestamp': datetime.utcnow().isoformat()
    }

    
    print(f"✅ Complete workflow finished in {processing_time}s")
    
    return jsonify(response), 200

@identify_bp.route('/model-info', methods=['GET'])
def model_info():
    """Get information about the loaded model"""
    info = get_model_info()
    return jsonify(info), 200

@identify_bp.route('/identification/<identification_id>', methods=['GET'])
def get_identification(identification_id):
    """
    Get stored identification by ID
    
    Args:
        identification_id: MongoDB ObjectId
        
    Returns:
        Complete identification document
    """
    try:
        db = get_db()
        
        # Find identification
        identification = db.identifications.find_one(
            {'_id': ObjectId(identification_id)}
        )
        
        if not identification:
            return jsonify({
                'success': False,
                'error': 'Identification not found'
            }), 404
        
        # Convert ObjectId to string for JSON serialization
        identification['_id'] = str(identification['_id'])
        if identification.get('image_id'):
            identification['image_id'] = str(identification['image_id'])
        
        # Convert datetime to ISO format
        if identification.get('identified_at'):
            identification['identified_at'] = identification['identified_at'].isoformat()
        
        return jsonify({
            'success': True,
            'identification': identification
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving identification: {str(e)}'
        }), 500

@identify_bp.route('/history', methods=['GET'])
def get_history():
    """
    Get identification history
    
    Query params:
        - limit: Number of results (default: 20)
        - offset: Skip results (default: 0)
        - sort: Sort order (default: -1 for newest first)
    """
    try:
        db = get_db()
        
        # Get query parameters
        limit = int(request.args.get('limit', 20))
        offset = int(request.args.get('offset', 0))
        
        # Get total count
        total = db.identifications.count_documents({})
        
        # Get identifications
        identifications = list(
            db.identifications
            .find()
            .sort('identified_at', -1)
            .skip(offset)
            .limit(limit)
        )
        
        # Convert ObjectIds and datetimes to strings
        for item in identifications:
            item['_id'] = str(item['_id'])
            if item.get('image_id'):
                item['image_id'] = str(item['image_id'])
            if item.get('identified_at'):
                item['identified_at'] = item['identified_at'].isoformat()
        
        return jsonify({
            'success': True,
            'total': total,
            'count': len(identifications),
            'identifications': identifications,
            'pagination': {
                'limit': limit,
                'offset': offset,
                'has_more': (offset + limit) < total
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error retrieving history: {str(e)}'
        }), 500
