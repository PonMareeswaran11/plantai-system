import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import ImageUploader from '../components/scanner/ImageUploader';
import ProcessingLoader from '../components/scanner/ProcessingLoader';
import { usePlantIdentify } from '../hooks/usePlantIdentify';
import { Sparkles, ArrowLeft } from 'lucide-react';

const Scanner = () => {
    const navigate = useNavigate();
    const { identify, loading, progress, error } = usePlantIdentify();
    const [selectedFile, setSelectedFile] = useState(null);
    const [previewUrl, setPreviewUrl] = useState(null);

    const handleImageSelect = (file, preview) => {
        setSelectedFile(file);
        setPreviewUrl(preview);
    };

    const handleClear = () => {
        setSelectedFile(null);
        setPreviewUrl(null);
    };

    const handleIdentify = async () => {
        if (!selectedFile) return;

        try {
            const result = await identify(selectedFile);
            // Navigate to results page with identification data
            navigate('/results', {
                state: {
                    identification: result,
                    imagePreview: previewUrl
                }
            });
        } catch (err) {
            console.error('Identification error:', err);
        }
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-background to-green-50">
            {/* Header */}
            <header className="bg-white shadow-sm border-b border-gray-200">
                <div className="max-w-7xl mx-auto px-4 py-4 sm:px-6 lg:px-8">
                    <div className="flex items-center justify-between">
                        <div className="flex items-center gap-4">
                            <button
                                onClick={() => navigate('/')}
                                className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                            >
                                <ArrowLeft size={24} className="text-gray-600" />
                            </button>
                            <div>
                                <h1 className="text-3xl font-heading font-bold text-primary">
                                    🌿 PlantAI Scanner
                                </h1>
                                <p className="text-gray-600 text-sm">Identify any plant instantly</p>
                            </div>
                        </div>
                    </div>
                </div>
            </header>

            {/* Main Content */}
            <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
                <div className="space-y-8">
                    {/* Instructions */}
                    <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
                        <div className="flex items-start gap-4">
                            <div className="p-3 bg-primary/10 rounded-lg">
                                <Sparkles className="text-primary" size={24} />
                            </div>
                            <div>
                                <h2 className="text-xl font-heading font-bold text-gray-800 mb-2">
                                    How It Works
                                </h2>
                                <ol className="space-y-2 text-gray-600">
                                    <li className="flex items-center gap-2">
                                        <span className="w-6 h-6 bg-primary text-white rounded-full flex items-center justify-center text-sm font-bold">1</span>
                                        Upload a clear photo of the plant
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="w-6 h-6 bg-primary text-white rounded-full flex items-center justify-center text-sm font-bold">2</span>
                                        Our AI identifies the plant species
                                    </li>
                                    <li className="flex items-center gap-2">
                                        <span className="w-6 h-6 bg-primary text-white rounded-full flex items-center justify-center text-sm font-bold">3</span>
                                        Get detailed information and ask questions
                                    </li>
                                </ol>
                            </div>
                        </div>
                    </div>

                    {/* Image Uploader */}
                    <ImageUploader
                        onImageSelect={handleImageSelect}
                        onClear={handleClear}
                    />

                    {/* Error Message */}
                    {error && (
                        <div className="bg-red-50 border border-red-200 rounded-xl p-4">
                            <p className="text-red-600 font-semibold">❌ {error}</p>
                        </div>
                    )}

                    {/* Identify Button */}
                    {selectedFile && !loading && (
                        <div className="flex justify-center">
                            <button
                                onClick={handleIdentify}
                                className="px-8 py-4 bg-gradient-to-r from-primary to-green-600 text-white 
                         rounded-xl font-heading font-bold text-lg shadow-lg hover:shadow-xl 
                         transform hover:scale-105 transition-all duration-200 flex items-center gap-2"
                            >
                                <Sparkles size={24} />
                                Identify Plant
                            </button>
                        </div>
                    )}
                </div>
            </main>

            {/* Loading Overlay */}
            {loading && <ProcessingLoader progress={progress} />}
        </div>
    );
};

export default Scanner;
