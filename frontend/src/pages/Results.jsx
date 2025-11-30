import React, { useState } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import {
    ArrowLeft, Sparkles, BookOpen, MessageCircle,
    Heart, Sprout, Leaf, Globe, Database
} from 'lucide-react';
import ChatInterface from '../components/chat/ChatInterface';
import InfoSection from '../components/results/InfoSection';
import CareGuide from '../components/results/CareGuide';
import CultivationInfo from '../components/results/CultivationInfo';
import MedicinalInfo from '../components/results/MedicinalInfo';
import EnvironmentalInfo from '../components/results/EnvironmentalInfo';

const Results = () => {
    const location = useLocation();
    const navigate = useNavigate();
    const { identification, imagePreview } = location.state || {};
    const [showChat, setShowChat] = useState(false);

    if (!identification) {
        return (
            <div className="min-h-screen bg-background flex items-center justify-center">
                <div className="text-center">
                    <h2 className="text-2xl font-heading font-bold text-gray-800 mb-4">
                        No identification data found
                    </h2>
                    <button
                        onClick={() => navigate('/scanner')}
                        className="px-6 py-3 bg-primary text-white rounded-lg font-semibold hover:bg-primary-dark"
                    >
                        Go to Scanner
                    </button>
                </div>
            </div>
        );
    }

    const {
        identification_id,
        plant_name,
        confidence_percentage,
        alternatives,
        plant_info
    } = identification;

    // Extract comprehensive info
    const summary = plant_info?.summary || '';
    const sources = plant_info?.sources || [];
    const careGuide = plant_info?.care_guide || {};
    const cultivation = plant_info?.cultivation || {};
    const medicinalUses = plant_info?.medicinal_uses || {};
    // const culinaryUses = plant_info?.culinary_uses || {};
    const environmental = plant_info?.environmental || {};
    const classification = plant_info?.classification || {};

    return (
        <div className="min-h-screen bg-gradient-to-br from-background to-green-50">
            {/* Header */}
            <header className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-10">
                <div className="max-w-7xl mx-auto px-4 py-4 sm:px-6 lg:px-8">
                    <div className="flex items-center gap-4">
                        <button
                            onClick={() => navigate('/scanner')}
                            className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                        >
                            <ArrowLeft size={24} className="text-gray-600" />
                        </button>
                        <div className="flex-1">
                            <h1 className="text-3xl font-heading font-bold text-primary">
                                {plant_name}
                            </h1>
                            <p className="text-gray-600 text-sm flex items-center gap-2 mt-1">
                                <Database size={14} />
                                Sources: {sources.join(', ') || 'Multiple'}
                            </p>
                        </div>
                    </div>
                </div>
            </header>

            {/* Main Content */}
            <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
                <div className="grid lg:grid-cols-3 gap-6">
                    {/* Left Column - Image & Confidence */}
                    <div className="lg:col-span-1 space-y-4">
                        {/* Image */}
                        <div className="bg-white rounded-2xl shadow-xl overflow-hidden sticky top-24">
                            {imagePreview && (
                                <img
                                    src={imagePreview}
                                    alt={plant_name}
                                    className="w-full h-64 object-cover"
                                />
                            )}

                            {/* Confidence */}
                            <div className="p-4">
                                <div className="flex items-center justify-between mb-2">
                                    <span className="text-sm font-semibold text-gray-600">Confidence</span>
                                    <span className="text-xl font-bold text-primary">{confidence_percentage}</span>
                                </div>
                                <div className="w-full bg-gray-200 rounded-full h-2">
                                    <div
                                        className="bg-gradient-to-r from-primary to-green-500 h-full rounded-full transition-all"
                                        style={{ width: confidence_percentage }}
                                    />
                                </div>
                            </div>

                            {/* Alternatives */}
                            {alternatives && alternatives.length > 1 && (
                                <div className="px-4 pb-4 border-t border-gray-100">
                                    <h4 className="text-sm font-semibold text-gray-700 mb-2 mt-3">
                                        Other Possibilities
                                    </h4>
                                    <div className="space-y-1">
                                        {alternatives.slice(1, 3).map((alt, index) => (
                                            <div key={index} className="flex justify-between text-sm">
                                                <span className="text-gray-600">{alt.name}</span>
                                                <span className="text-gray-500">{(alt.confidence * 100).toFixed(1)}%</span>
                                            </div>
                                        ))}
                                    </div>
                                </div>
                            )}

                            {/* Action Buttons */}
                            <div className="p-4 space-y-2 bg-gray-50 border-t border-gray-100">
                                <button
                                    onClick={() => setShowChat(true)}
                                    className="w-full px-4 py-3 bg-purple-500 text-white rounded-xl font-semibold 
                           hover:bg-purple-600 transition-colors flex items-center justify-center gap-2"
                                >
                                    <MessageCircle size={20} />
                                    Ask Questions
                                </button>
                                <button
                                    onClick={() => navigate('/scanner')}
                                    className="w-full px-4 py-3 bg-white text-primary rounded-xl font-semibold 
                           border-2 border-primary hover:bg-primary hover:text-white transition-colors"
                                >
                                    Scan Another Plant
                                </button>
                            </div>
                        </div>
                    </div>

                    {/* Right Column - Comprehensive Information */}
                    <div className="lg:col-span-2 space-y-4">
                        {/* Summary */}
                        {summary && (
                            <div className="bg-white rounded-2xl shadow-xl p-6">
                                <div className="flex items-center gap-3 mb-4">
                                    <Sparkles className="text-primary" size={28} />
                                    <h2 className="text-2xl font-heading font-bold text-gray-800">
                                        About {plant_name}
                                    </h2>
                                </div>
                                <p className="text-gray-700 leading-relaxed">
                                    {summary}
                                </p>
                            </div>
                        )}

                        {/* Care Guide */}
                        <InfoSection
                            title="Plant Care Guide"
                            icon={<Sprout size={24} />}
                            defaultOpen={true}
                        >
                            <CareGuide careGuide={careGuide} />
                        </InfoSection>

                        {/* Cultivation Information */}
                        {cultivation && Object.keys(cultivation).length > 0 && (
                            <InfoSection
                                title="Cultivation & Growing"
                                icon={<Leaf size={24} />}
                            >
                                <CultivationInfo cultivation={cultivation} />
                            </InfoSection>
                        )}

                        {/* Medicinal Uses */}
                        {medicinalUses && Object.keys(medicinalUses).length > 0 && (
                            <InfoSection
                                title="Medicinal & Health Benefits"
                                icon={<Heart size={24} />}
                            >
                                <MedicinalInfo medicinalUses={medicinalUses} />
                            </InfoSection>
                        )}

                        {/* Environmental Information */}
                        {environmental && Object.keys(environmental).length > 0 && (
                            <InfoSection
                                title="Environmental Information"
                                icon={<Globe size={24} />}
                            >
                                <EnvironmentalInfo environmental={environmental} />
                            </InfoSection>
                        )}

                        {/* Scientific Classification */}
                        {classification && Object.keys(classification).length > 0 && (
                            <InfoSection
                                title="Scientific Classification"
                                icon={<BookOpen size={24} />}
                            >
                                <div className="space-y-2">
                                    {Object.entries(classification).map(([key, value], index) => (
                                        <div key={index} className="flex justify-between items-center py-2 border-b border-gray-100 last:border-0">
                                            <span className="text-gray-600 font-semibold text-sm">{key}:</span>
                                            <span className="text-gray-800 text-sm">{value}</span>
                                        </div>
                                    ))}
                                </div>
                            </InfoSection>
                        )}
                    </div>
                </div>
            </main>

            {/* Chat Interface Modal */}
            {showChat && identification_id && (
                <ChatInterface
                    identificationId={identification_id}
                    plantName={plant_name}
                    onClose={() => setShowChat(false)}
                />
            )}
        </div>
    );
};

export default Results;
