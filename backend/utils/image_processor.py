from PIL import Image
import io

def validate_image_content(file):
    """
    Validate that file is actually an image
    
    Returns:
        (is_valid, error_message)
    """
    try:
        # Try to open as image
        image = Image.open(file)
        image.verify()  # Verify it's an actual image
        
        # Reset file pointer
        file.seek(0)
        
        return True, None
    except Exception as e:
        return False, f"Invalid image file: {str(e)}"

def get_image_info(file):
    """Get basic information about the image"""
    try:
        image = Image.open(file)
        info = {
            'format': image.format,
            'mode': image.mode,
            'size': image.size,
            'width': image.width,
            'height': image.height
        }
        file.seek(0)  # Reset pointer
        return info
    except Exception as e:
        return None
