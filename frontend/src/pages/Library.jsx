import React from 'react';
import { useNavigate } from 'react-router-dom';
import { ArrowLeft, History } from 'lucide-react';

const Library = () => {
    const navigate = useNavigate();

    return (
        <div className="min-h-screen bg-gradient-to-br from-background to-green-50">
            {/* Header */}
            <header className="bg-white shadow-sm border-b border-gray-200">
                <div className="max-w-7xl mx-auto px-4 py-4 sm:px-6 lg:px-8">
                    <div className="flex items-center gap-4">
                        <button
                            onClick={() => navigate('/')}
                            className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                        >
                            <ArrowLeft size={24} className="text-gray-600" />
                        </button>
                        <div>
                            <h1 className="text-3xl font-heading font-bold text-primary">
                                Plant Library
                            </h1>
                            <p className="text-gray-600 text-sm">Your identification history</p>
                        </div>
                    </div>
                </div>
            </header>

            {/* Main Content */}
            <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
                <div className="bg-white rounded-2xl shadow-xl p-12 text-center">
                    <History size={64} className="mx-auto text-gray-400 mb-4" />
                    <h2 className="text-2xl font-heading font-bold text-gray-800 mb-2">
                        Library Coming Soon
                    </h2>
                    <p className="text-gray-600 mb-6">
                        This feature will display your plant identification history
                    </p>
                    <button
                        onClick={() => navigate('/scanner')}
                        className="px-6 py-3 bg-primary text-white rounded-lg font-semibold hover:bg-primary-dark transition-colors"
                    >
                        Scan Your First Plant
                    </button>
                </div>
            </main>
        </div>
    );
};

export default Library;
