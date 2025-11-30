import React from 'react';
import { Globe, MapPin, Thermometer, TrendingUp, AlertTriangle } from 'lucide-react';

const EnvironmentalInfo = ({ environmental }) => {
    if (!environmental || Object.keys(environmental).length === 0) {
        return (
            <p className="text-gray-600 text-sm">
                Environmental information not available.
            </p>
        );
    }

    const infoItems = [
        {
            icon: <Globe size={18} className="text-blue-500" />,
            label: 'Native To',
            value: environmental.native_to
        },
        {
            icon: <MapPin size={18} className="text-green-500" />,
            label: 'Hardiness Zones',
            value: environmental.hardiness_zones
        },
        {
            icon: <TrendingUp size={18} className="text-purple-500" />,
            label: 'Growth Rate',
            value: environmental.growth_rate
        },
        {
            icon: <Thermometer size={18} className="text-orange-500" />,
            label: 'Mature Size',
            value: environmental.mature_size
        }
    ];

    return (
        <div className="space-y-3">
            {infoItems.map((item, index) => (
                item.value && (
                    <div key={index} className="flex items-start gap-3 p-3 bg-white rounded-lg border border-gray-200">
                        <div className="flex-shrink-0 mt-0.5">
                            {item.icon}
                        </div>
                        <div className="flex-1">
                            <h4 className="font-semibold text-gray-800 text-sm">
                                {item.label}
                            </h4>
                            <p className="text-gray-600 text-sm mt-1">
                                {item.value}
                            </p>
                        </div>
                    </div>
                )
            ))}

            {/* Toxicity Warning */}
            {environmental.toxicity && (
                <div className="p-4 bg-amber-50 rounded-lg border border-amber-200">
                    <div className="flex items-center gap-2 mb-2">
                        <AlertTriangle size={18} className="text-amber-600" />
                        <h4 className="font-semibold text-amber-800">Toxicity Information</h4>
                    </div>
                    <p className="text-sm text-gray-700">
                        {environmental.toxicity}
                    </p>
                </div>
            )}
        </div>
    );
};

export default EnvironmentalInfo;
