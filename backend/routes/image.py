from flask import Blueprint, send_file, jsonify
from services.storage_service import get_image_from_gridfs
from bson import ObjectId
import io

image_bp = Blueprint('image', __name__)

@image_bp.route('/image/<file_id>', methods=['GET'])
def get_image(file_id):
    """
    Serve image from GridFS
    
    Args:
        file_id: ObjectId of the image in GridFS
        
    Returns:
        Image file
    """
    try:
        # Get image from GridFS
        image_file = get_image_from_gridfs(file_id)
        
        # Send file
        return send_file(
            io.BytesIO(image_file.read()),
            mimetype=image_file.content_type or 'image/jpeg',
            as_attachment=False
        )
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Image not found: {str(e)}'
        }), 404
