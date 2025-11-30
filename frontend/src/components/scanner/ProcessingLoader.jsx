import React from 'react';
import { Loader2, Brain, Leaf, Database } from 'lucide-react';

const ProcessingLoader = ({ progress = 0, stage = 'uploading' }) => {
    const stages = [
        { key: 'uploading', icon: Loader2, label: 'Uploading Image', color: 'text-blue-500' },
        { key: 'identifying', icon: Brain, label: 'Identifying Plant', color: 'text-purple-500' },
        { key: 'fetching', icon: Leaf, label: 'Fetching Information', color: 'text-green-500' },
        { key: 'storing', icon: Database, label: 'Storing Data', color: 'text-orange-500' }
    ];

    const currentStage = stages.find(s => s.key === stage) || stages[0];
    const Icon = currentStage.icon;

    return (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50">
            <div className="bg-white rounded-2xl p-8 max-w-md w-full mx-4 shadow-2xl">
                {/* Animated Icon */}
                <div className="flex justify-center mb-6">
                    <div className={`${currentStage.color} animate-spin`}>
                        <Icon size={64} strokeWidth={2} />
                    </div>
                </div>

                {/* Stage Label */}
                <h3 className="text-2xl font-heading font-bold text-center text-gray-800 mb-6">
                    {currentStage.label}
                </h3>

                {/* Progress Bar */}
                <div className="mb-6">
                    <div className="w-full bg-gray-200 rounded-full h-3 overflow-hidden">
                        <div
                            className="bg-gradient-to-r from-primary to-green-500 h-full transition-all duration-300 ease-out rounded-full"
                            style={{ width: `${progress}%` }}
                        />
                    </div>
                    <p className="text-center text-gray-600 mt-2 font-semibold">
                        {progress}%
                    </p>
                </div>

                {/* Stage Indicators */}
                <div className="flex justify-between items-center">
                    {stages.map((s, index) => {
                        const StageIcon = s.icon;
                        const isActive = s.key === stage;
                        const isPast = stages.indexOf(currentStage) > index;

                        return (
                            <div key={s.key} className="flex flex-col items-center">
                                <div
                                    className={`
                    w-10 h-10 rounded-full flex items-center justify-center transition-all
                    ${isActive ? `${s.color} bg-current/10` : ''}
                    ${isPast ? 'bg-green-500 text-white' : 'bg-gray-200 text-gray-400'}
                  `}
                                >
                                    <StageIcon size={20} />
                                </div>
                                <span className="text-xs text-gray-600 mt-1 text-center max-w-[60px]">
                                    {s.label.split(' ')[0]}
                                </span>
                            </div>
                        );
                    })}
                </div>

                {/* Loading Message */}
                <p className="text-center text-gray-500 mt-6 text-sm">
                    Please wait while we analyze your plant...
                </p>
            </div>
        </div>
    );
};

export default ProcessingLoader;
