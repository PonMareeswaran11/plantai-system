import torch
import torch.nn as nn
from torchvision import transforms
from torchvision.models import efficientnet_b0
from PIL import Image
import json
import os
import io

# Device configuration
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"🔧 Using device: {device}")

# Load class names
class_names_path = os.path.join('models', 'class_names.json')
with open(class_names_path, 'r') as f:
    class_data = json.load(f)
    CLASS_NAMES = class_data['classes']

print(f"📚 Loaded {len(CLASS_NAMES)} plant classes")

# Image transformation pipeline
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Load model
MODEL_PATH = 'models/plant_classifier_efficientnet.pth'
model = None

def load_model():
    """Load the EfficientNet model"""
    global model
    
    try:
        # Create model architecture
        model = efficientnet_b0(pretrained=False)
        model.classifier[1] = nn.Linear(model.classifier[1].in_features, len(CLASS_NAMES))
        
        # Load weights
        model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
        model = model.to(device)
        model.eval()
        
        print(f"✅ Model loaded successfully from {MODEL_PATH}")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {str(e)}")
        return False

# Load model on module import
load_model()

def preprocess_image(image_file):
    """
    Preprocess image for model prediction
    
    Args:
        image_file: File object or bytes
        
    Returns:
        Preprocessed tensor
    """
    try:
        # Read image
        if isinstance(image_file, bytes):
            image = Image.open(io.BytesIO(image_file))
        else:
            image = Image.open(image_file)
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Apply transformations
        image_tensor = transform(image)
        image_tensor = image_tensor.unsqueeze(0)  # Add batch dimension
        
        return image_tensor
    
    except Exception as e:
        raise ValueError(f"Error preprocessing image: {str(e)}")

def predict_plant(image_file):
    """
    Predict plant species from image
    
    Args:
        image_file: Uploaded file object
        
    Returns:
        Dictionary containing prediction results
    """
    global model
    
    if model is None:
        return {
            'success': False,
            'error': 'Model not loaded. Please check model file.'
        }
    
    try:
        # Preprocess image
        image_tensor = preprocess_image(image_file)
        image_tensor = image_tensor.to(device)
        
        # Make prediction
        with torch.no_grad():
            outputs = model(image_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probabilities, 1)
            
            # Get top 3 predictions
            top3_prob, top3_idx = torch.topk(probabilities, 3, dim=1)
            
        # Get predicted class
        predicted_class = CLASS_NAMES[predicted.item()]
        confidence_score = confidence.item()
        
        # Get alternatives (top 3)
        alternatives = []
        for i in range(3):
            alt_class = CLASS_NAMES[top3_idx[0][i].item()]
            alt_conf = top3_prob[0][i].item()
            alternatives.append({
                'name': alt_class,
                'confidence': round(alt_conf, 4)
            })
        
        print(f"🌿 Prediction: {predicted_class} ({confidence_score:.2%})")
        
        return {
            'success': True,
            'plant_name': predicted_class,
            'confidence': round(confidence_score, 4),
            'alternatives': alternatives
        }
        
    except Exception as e:
        print(f"❌ Prediction error: {str(e)}")
        return {
            'success': False,
            'error': f'Prediction failed: {str(e)}'
        }

def get_model_info():
    """Get information about the loaded model"""
    return {
        'model_loaded': model is not None,
        'device': str(device),
        'num_classes': len(CLASS_NAMES),
        'classes': CLASS_NAMES
    }
