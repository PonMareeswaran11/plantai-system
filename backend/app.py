from flask import Flask, jsonify, g
from flask_cors import CORS
from flask_pymongo import PyMongo
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for React frontend
CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
app.config['MONGO_URI'] = os.getenv('MONGO_URI')

# Initialize MongoDB
print("🔗 Connecting to MongoDB...")
mongo = PyMongo(app)
db = mongo.db

# Test connection
try:
    db.command('ping')
    print("✅ MongoDB connected successfully")
except Exception as e:
    print(f"❌ MongoDB connection failed: {str(e)}")

# Initialize GridFS
from services.storage_service import init_gridfs
init_gridfs(db)

# Import blueprints
from routes.identify import identify_bp
from routes.image import image_bp
from routes.qa import qa_bp

# Register blueprints and pass db reference
app.register_blueprint(identify_bp, url_prefix='/api')
app.register_blueprint(image_bp, url_prefix='/api')
app.register_blueprint(qa_bp, url_prefix='/api')

# Make db available to blueprints
@app.before_request
def before_request():
    g.db = db

# Root route
@app.route('/')
def home():
    return jsonify({
        'message': 'PlantAI Backend API',
        'status': 'running',
        'version': '1.0.0',
        'endpoints': {
            'health': '/api/health',
            'identify': '/api/identify (POST)',
            'model_info': '/api/model-info (GET)',
            'identification': '/api/identification/<id> (GET)',
            'history': '/api/history (GET)',
            'image': '/api/image/<file_id> (GET)',
            'qa': '/api/qa (POST)',
            'chat': '/api/chat/<identification_id> (GET)',
            'suggested_questions': '/api/suggested-questions/<identification_id> (GET)'
        }
    })


# Health check route
@app.route('/api/health')
def health_check():
    # Test MongoDB connection
    try:
        db.command('ping')
        db_status = 'connected'
        
        # Test database write
        test_doc = db.test_connection.insert_one({'test': 'write', 'timestamp': 'now'})
        db.test_connection.delete_one({'_id': test_doc.inserted_id})
        db_write = 'ok'
    except Exception as e:
        db_status = f'error: {str(e)}'
        db_write = 'failed'
    
    return jsonify({
        'status': 'healthy',
        'database': db_status,
        'database_write': db_write,
        'ml_model': 'loaded'
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(413)
def file_too_large(error):
    return jsonify({'error': 'File too large. Maximum size: 16MB'}), 413

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("🌿 PlantAI Backend Starting...")
    print("📍 Running on: http://localhost:5000")
    print("🔧 Debug mode: ON")
    print("🧠 ML Model: EfficientNet-B0")
    print("📊 Plant Classes: 13")
    print("🗄️  Database: MongoDB")
    print("=" * 60)
    app.run(debug=True, port=5000, host='0.0.0.0')
