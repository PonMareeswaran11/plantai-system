\# 🌿 PlantAI - AI-Powered Plant Identification System



!\[PlantAI Banner](https://img.shields.io/badge/AI-Plant%20Identification-green)

!\[Python](https://img.shields.io/badge/Python-3.8+-blue)

!\[React](https://img.shields.io/badge/React-18-blue)

!\[PyTorch](https://img.shields.io/badge/PyTorch-2.0-red)



\## 📖 Project Description



PlantAI is a full-stack AI application that identifies plant species from images and provides comprehensive botanical information. Built with React, Flask, and PyTorch, it combines computer vision (EfficientNet-B0) and natural language processing (FLAN-T5) to deliver an intelligent plant care assistant.



\## ✨ Features



\- 🔍 \*\*AI-Powered Plant Identification\*\* - Identify 13 plant species with high accuracy

\- 📚 \*\*Comprehensive Information\*\* - Multi-source botanical data (Wikipedia + Knowledge Base)

\- 💬 \*\*Interactive Q\&A Chat\*\* - Ask questions about plants using FLAN-T5 AI

\- 🌱 \*\*Detailed Care Guides\*\* - Watering, sunlight, soil, temperature, and pest information

\- 🏥 \*\*Medicinal Information\*\* - Traditional uses and health benefits with disclaimers

\- 🌍 \*\*Environmental Data\*\* - Native regions, hardiness zones, growth rates

\- 📊 \*\*Confidence Scoring\*\* - Visual confidence indicators for predictions

\- 💾 \*\*History Tracking\*\* - MongoDB-based identification history

\- 🎨 \*\*Beautiful UI\*\* - Responsive React interface with Tailwind CSS



\## 🛠️ Technology Stack



\### Frontend

\- \*\*React 18\*\* - UI framework

\- \*\*React Router 6\*\* - Navigation

\- \*\*Tailwind CSS\*\* - Styling

\- \*\*Axios\*\* - API requests

\- \*\*Lucide React\*\* - Icons



\### Backend

\- \*\*Python 3.8+\*\* - Programming language

\- \*\*Flask\*\* - Web framework

\- \*\*PyMongo\*\* - MongoDB driver

\- \*\*Beautiful Soup\*\* - Web scraping



\### AI/ML Models

\- \*\*PyTorch\*\* - Deep learning framework

\- \*\*EfficientNet-B0\*\* - Plant image classification (13 species)

\- \*\*FLAN-T5-Base\*\* - Question answering system

\- \*\*Transformers\*\* - Hugging Face library



\### Database

\- \*\*MongoDB Atlas\*\* - Cloud database

\- \*\*GridFS\*\* - Image storage



\## 🚀 Getting Started



\### Prerequisites



\- Python 3.8+

\- Node.js 14+

\- MongoDB Atlas account

\- Git



\### Backend Setup



1\. Navigate to backend directory:

&nbsp;	- cd backend

2\. Create virtual environment:

&nbsp;	- python -m venv venv

&nbsp;	- venv\\Scripts\\activate # Windows

3\. Install dependencies:

&nbsp;	- pip install -r requirements.txt

4\. Create `.env` file with your MongoDB credentials:

&nbsp;	- MONGODB\_URI=your\_mongodb\_connection\_string



5\. Download the trained model and place in `models/` folder



6\. Run the Flask server:

&nbsp;	- python app.py



Backend runs on: `http://localhost:5000`



\### Frontend Setup



1\. Navigate to frontend directory:

&nbsp;	- cd frontend



2\. Install dependencies:

&nbsp;	- npm install



3\. Create `.env` file:

&nbsp;	- REACT\_APP\_API\_URL=http://localhost:5000/api



4\. Start development server:

&nbsp;	- npm start





Frontend runs on: `http://localhost:3000`



\## 📁 Project Structure



plant-identification-app/

├── backend/

│ ├── models/ # ML models

│ ├── routes/ # API endpoints

│ ├── services/ # Business logic

│ ├── app.py # Flask application

│ └── requirements.txt # Python dependencies

├── frontend/

│ ├── public/ # Static files

│ ├── src/

│ │ ├── components/ # React components

│ │ ├── pages/ # Page components

│ │ ├── hooks/ # Custom hooks

│ │ └── services/ # API service

│ └── package.json # Node dependencies

└── README.md



\## 🎯 API Endpoints



\- `POST /api/identify` - Identify plant from image

\- `GET /api/identification/<id>` - Get identification details

\- `GET /api/history` - Get identification history

\- `POST /api/qa` - Ask questions about plants

\- `GET /api/chat/<id>` - Get chat history

\- `GET /api/suggested-questions/<id>` - Get suggested questions

\- `GET /api/model-info` - Get model information

\- `GET /api/image/<id>` - Get stored image



\## 📊 Supported Plant Species



1\. Bamboo

2\. Curry Leaf

3\. Guava

4\. Hibiscus

5\. Jasmine

6\. Lemon

7\. Mango

8\. Mentha (Mint)

9\. Neem

10\. Papaya

11\. Pomegranate

12\. Rose

13\. Tulasi (Holy Basil)



\## 📄 License



This project is developed for educational purposes.



\## 🙏 Acknowledgments



\- EfficientNet model architecture

\- FLAN-T5 language model by Google

\- Wikipedia for botanical information

\- Hugging Face for model hosting



\## 📧 Contact



For questions or feedback, please contact: marees11032005@gmail.com



