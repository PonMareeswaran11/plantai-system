from gridfs import GridFS
from werkzeug.utils import secure_filename
from bson import ObjectId
import io

# This will be initialized in app.py
fs = None

def init_gridfs(mongo_db):
    """Initialize GridFS with MongoDB connection"""
    global fs
    fs = GridFS(mongo_db)
    print("✅ GridFS initialized")

def save_image_to_gridfs(file, metadata=None):
    """
    Save image to MongoDB GridFS
    
    Args:
        file: File object
        metadata: Optional metadata dict
        
    Returns:
        ObjectId of saved file
    """
    try:
        filename = secure_filename(file.filename)
        content_type = file.content_type or 'image/jpeg'
        
        # Reset file pointer
        file.seek(0)
        
        # Save to GridFS
        file_id = fs.put(
            file,
            filename=filename,
            content_type=content_type,
            metadata=metadata or {}
        )
        
        print(f"✅ Image saved to GridFS: {file_id}")
        return file_id
        
    except Exception as e:
        print(f"❌ Error saving image to GridFS: {str(e)}")
        raise

def get_image_from_gridfs(file_id):
    """
    Retrieve image from GridFS
    
    Args:
        file_id: ObjectId or string
        
    Returns:
        GridOut object
    """
    try:
        if isinstance(file_id, str):
            file_id = ObjectId(file_id)
        
        return fs.get(file_id)
    except Exception as e:
        print(f"❌ Error retrieving image from GridFS: {str(e)}")
        raise

def delete_image_from_gridfs(file_id):
    """Delete image from GridFS"""
    try:
        if isinstance(file_id, str):
            file_id = ObjectId(file_id)
        
        fs.delete(file_id)
        print(f"✅ Image deleted from GridFS: {file_id}")
    except Exception as e:
        print(f"❌ Error deleting image from GridFS: {str(e)}")
        raise
