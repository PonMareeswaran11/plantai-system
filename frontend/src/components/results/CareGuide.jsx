import React from 'react';
import { Droplets, Sun, Thermometer, Sprout, Scissors, Bug } from 'lucide-react';

const CareGuide = ({ careGuide }) => {
    if (!careGuide || Object.keys(careGuide).length === 0) {
        return (
            <p className="text-gray-600 text-sm">
                Care guide information not available for this plant.
            </p>
        );
    }

    const careItems = [
        {
            icon: <Droplets size={20} />,
            label: 'Watering',
            value: careGuide.watering,
            color: 'text-blue-500'
        },
        {
            icon: <Sun size={20} />,
            label: 'Sunlight',
            value: careGuide.sunlight,
            color: 'text-yellow-500'
        },
        {
            icon: <Thermometer size={20} />,
            label: 'Temperature',
            value: careGuide.temperature,
            color: 'text-red-500'
        },
        {
            icon: <Sprout size={20} />,
            label: 'Soil',
            value: careGuide.soil,
            color: 'text-green-500'
        },
        {
            icon: <Scissors size={20} />,
            label: 'Pruning',
            value: careGuide.pruning,
            color: 'text-purple-500'
        },
        {
            icon: <Bug size={20} />,
            label: 'Pests',
            value: careGuide.pests,
            color: 'text-orange-500'
        }
    ];

    return (
        <div className="space-y-4">
            {/* Difficulty Badge */}
            {careGuide.difficulty && (
                <div className="inline-flex items-center gap-2 px-4 py-2 bg-primary/10 rounded-full">
                    <span className="text-sm font-semibold text-primary">
                        Difficulty: {careGuide.difficulty}
                    </span>
                </div>
            )}

            {/* Care Items */}
            <div className="space-y-3">
                {careItems.map((item, index) => (
                    item.value && (
                        <div key={index} className="flex gap-3 p-3 bg-white rounded-lg border border-gray-200">
                            <div className={`flex-shrink-0 ${item.color}`}>
                                {item.icon}
                            </div>
                            <div className="flex-1">
                                <h4 className="font-semibold text-gray-800 text-sm mb-1">
                                    {item.label}
                                </h4>
                                <p className="text-gray-600 text-sm leading-relaxed">
                                    {item.value}
                                </p>
                            </div>
                        </div>
                    )
                ))}
            </div>

            {/* Fertilizer */}
            {careGuide.fertilizer && (
                <div className="p-4 bg-green-50 rounded-lg border border-green-200">
                    <h4 className="font-semibold text-green-800 text-sm mb-2">
                        💊 Fertilization
                    </h4>
                    <p className="text-gray-700 text-sm">
                        {careGuide.fertilizer}
                    </p>
                </div>
            )}
        </div>
    );
};

export default CareGuide;
