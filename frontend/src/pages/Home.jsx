import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { testBackendConnection } from '../services/api';
import { Camera, BookOpen, History, Sparkles, CheckCircle, XCircle, Loader2 } from 'lucide-react';

const Home = () => {
    const navigate = useNavigate();
    const [backendStatus, setBackendStatus] = useState('checking');

    useEffect(() => {
        checkBackend();
    }, []);

    const checkBackend = async () => {
        const result = await testBackendConnection();
        setBackendStatus(result.success ? 'connected' : 'disconnected');
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-background via-green-50 to-background">
            {/* Hero Section */}
            <div className="relative overflow-hidden">
                {/* Decorative Background */}
                <div className="absolute inset-0 overflow-hidden">
                    <div className="absolute -top-40 -right-40 w-80 h-80 bg-primary/10 rounded-full blur-3xl"></div>
                    <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-green-500/10 rounded-full blur-3xl"></div>
                </div>

                {/* Content */}
                <div className="relative max-w-7xl mx-auto px-4 py-16 sm:px-6 lg:px-8">
                    {/* Header with Status */}
                    <div className="flex justify-between items-start mb-12">
                        <div className="flex items-center gap-3">
                            <div className="text-6xl">🌿</div>
                            <div>
                                <h1 className="text-5xl font-heading font-bold text-primary">
                                    PlantAI
                                </h1>
                                <p className="text-gray-600 text-lg">Smart Plant Identification System</p>
                            </div>
                        </div>

                        {/* Backend Status Badge */}
                        <div className={`
              flex items-center gap-2 px-4 py-2 rounded-full text-sm font-semibold
              ${backendStatus === 'connected'
                                ? 'bg-green-100 text-green-700'
                                : backendStatus === 'checking'
                                    ? 'bg-gray-100 text-gray-700'
                                    : 'bg-red-100 text-red-700'
                            }
            `}>
                            {backendStatus === 'checking' && <Loader2 size={16} className="animate-spin" />}
                            {backendStatus === 'connected' && <CheckCircle size={16} />}
                            {backendStatus === 'disconnected' && <XCircle size={16} />}
                            <span>
                                {backendStatus === 'checking' ? 'Checking...' :
                                    backendStatus === 'connected' ? 'Backend Online' :
                                        'Backend Offline'}
                            </span>
                        </div>
                    </div>

                    {/* Hero Content */}
                    <div className="grid md:grid-cols-2 gap-12 items-center">
                        {/* Left Column - Text */}
                        <div className="space-y-6">
                            <h2 className="text-4xl md:text-5xl font-heading font-bold text-gray-800 leading-tight">
                                Discover Nature
                                <span className="block text-primary">One Snap at a Time</span>
                            </h2>

                            <p className="text-xl text-gray-600 leading-relaxed">
                                Identify any plant instantly using advanced AI technology.
                                Get detailed information, care tips, and ask questions about your plants.
                            </p>

                            {/* CTA Buttons */}
                            <div className="flex flex-wrap gap-4 pt-4">
                                <button
                                    onClick={() => navigate('/scanner')}
                                    className="group px-8 py-4 bg-gradient-to-r from-primary to-green-600 
                           text-white rounded-xl font-heading font-bold text-lg shadow-lg 
                           hover:shadow-xl transform hover:scale-105 transition-all duration-200 
                           flex items-center gap-3"
                                >
                                    <Camera size={24} />
                                    Start Scanning
                                    <Sparkles size={20} className="group-hover:rotate-12 transition-transform" />
                                </button>

                                <button
                                    onClick={() => navigate('/library')}
                                    className="px-8 py-4 bg-white text-primary rounded-xl font-heading 
                           font-bold text-lg shadow-lg hover:shadow-xl border-2 border-primary
                           transform hover:scale-105 transition-all duration-200 
                           flex items-center gap-3"
                                >
                                    <History size={24} />
                                    View History
                                </button>
                            </div>

                            {/* Stats */}
                            <div className="grid grid-cols-3 gap-4 pt-8">
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-primary">13</div>
                                    <div className="text-sm text-gray-600">Plant Species</div>
                                </div>
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-primary">2</div>
                                    <div className="text-sm text-gray-600">AI Models</div>
                                </div>
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-primary">Fast</div>
                                    <div className="text-sm text-gray-600">Results</div>
                                </div>
                            </div>
                        </div>

                        {/* Right Column - Feature Cards */}
                        <div className="space-y-4">
                            <FeatureCard
                                icon={<Camera size={32} className="text-primary" />}
                                title="AI-Powered Identification"
                                description="Upload a photo and let our EfficientNet model identify the plant with high accuracy."
                                gradient="from-blue-50 to-primary/10"
                            />
                            <FeatureCard
                                icon={<BookOpen size={32} className="text-green-600" />}
                                title="Detailed Information"
                                description="Get comprehensive plant info from Wikipedia including care tips and uses."
                                gradient="from-green-50 to-green-100"
                            />
                            <FeatureCard
                                icon={<Sparkles size={32} className="text-purple-600" />}
                                title="Ask Questions"
                                description="Chat with AI about your plant using FLAN-T5 powered Q&A system."
                                gradient="from-purple-50 to-purple-100"
                            />
                        </div>
                    </div>
                </div>
            </div>

            {/* How It Works Section */}
            <div className="bg-white py-16">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 className="text-3xl font-heading font-bold text-center text-gray-800 mb-12">
                        How It Works
                    </h2>

                    <div className="grid md:grid-cols-3 gap-8">
                        <StepCard
                            number="1"
                            title="Capture"
                            description="Take a clear photo of the plant you want to identify"
                            icon="📸"
                        />
                        <StepCard
                            number="2"
                            title="Identify"
                            description="Our AI analyzes the image and identifies the species"
                            icon="🧠"
                        />
                        <StepCard
                            number="3"
                            title="Learn"
                            description="Get detailed information and ask questions about your plant"
                            icon="💬"
                        />
                    </div>
                </div>
            </div>

            {/* Tech Stack Section */}
            <div className="bg-gray-50 py-16">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 className="text-3xl font-heading font-bold text-center text-gray-800 mb-12">
                        Powered by Advanced Technology
                    </h2>

                    <div className="grid grid-cols-2 md:grid-cols-5 gap-6">
                        <TechBadge name="React" color="bg-blue-500" />
                        <TechBadge name="Flask" color="bg-gray-700" />
                        <TechBadge name="PyTorch" color="bg-orange-500" />
                        <TechBadge name="MongoDB" color="bg-green-600" />
                        <TechBadge name="FLAN-T5" color="bg-purple-600" />
                    </div>
                </div>
            </div>

            {/* Footer */}
            <footer className="bg-primary text-white py-8">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
                    <p className="text-lg font-semibold mb-2">PlantAI - Your Plant Companion</p>
                    <p className="text-sm opacity-80">
                        Developed with 🌿 using Machine Learning and AI
                    </p>
                </div>
            </footer>
        </div>
    );
};

// Feature Card Component
const FeatureCard = ({ icon, title, description, gradient }) => (
    <div className={`
    bg-gradient-to-br ${gradient} rounded-2xl p-6 shadow-lg 
    hover:shadow-xl transform hover:-translate-y-1 transition-all duration-200
  `}>
        <div className="flex items-start gap-4">
            <div className="p-3 bg-white rounded-xl shadow-md">
                {icon}
            </div>
            <div>
                <h3 className="text-xl font-heading font-bold text-gray-800 mb-2">
                    {title}
                </h3>
                <p className="text-gray-600">
                    {description}
                </p>
            </div>
        </div>
    </div>
);

// Step Card Component
const StepCard = ({ number, title, description, icon }) => (
    <div className="text-center">
        <div className="flex justify-center mb-4">
            <div className="relative">
                <div className="text-6xl">{icon}</div>
                <div className="absolute -top-2 -right-2 w-8 h-8 bg-primary text-white 
                      rounded-full flex items-center justify-center font-bold text-sm">
                    {number}
                </div>
            </div>
        </div>
        <h3 className="text-xl font-heading font-bold text-gray-800 mb-2">
            {title}
        </h3>
        <p className="text-gray-600">
            {description}
        </p>
    </div>
);

// Tech Badge Component
const TechBadge = ({ name, color }) => (
    <div className={`
    ${color} text-white rounded-xl p-4 text-center font-bold shadow-lg
    hover:shadow-xl transform hover:scale-105 transition-all duration-200
  `}>
        {name}
    </div>
);

export default Home;
