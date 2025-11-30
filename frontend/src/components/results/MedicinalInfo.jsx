import React from 'react';
import { Heart, AlertCircle, Beaker } from 'lucide-react';

const MedicinalInfo = ({ medicinalUses }) => {
    if (!medicinalUses || Object.keys(medicinalUses).length === 0) {
        return (
            <p className="text-gray-600 text-sm">
                Medicinal information not available.
            </p>
        );
    }

    const renderList = (items, icon, title, bgColor, borderColor) => {
        if (!items || items.length === 0) return null;

        return (
            <div className={`p-4 ${bgColor} rounded-lg border ${borderColor} mb-4`}>
                <div className="flex items-center gap-2 mb-3">
                    {icon}
                    <h4 className="font-semibold text-gray-800">{title}</h4>
                </div>
                <ul className="space-y-2">
                    {items.slice(0, 3).map((item, index) => (
                        <li key={index} className="text-sm text-gray-700 leading-relaxed">
                            • {item}
                        </li>
                    ))}
                </ul>
            </div>
        );
    };

    return (
        <div className="space-y-3">
            {/* Disclaimer */}
            <div className="p-3 bg-yellow-50 rounded-lg border border-yellow-200 flex items-start gap-2">
                <AlertCircle size={18} className="text-yellow-600 flex-shrink-0 mt-0.5" />
                <p className="text-xs text-yellow-800">
                    <strong>Disclaimer:</strong> This information is for educational purposes only.
                    Always consult healthcare professionals before using plants medicinally.
                </p>
            </div>

            {renderList(
                medicinalUses.traditional_uses,
                <Heart size={18} className="text-red-500" />,
                'Traditional Uses',
                'bg-red-50',
                'border-red-200'
            )}

            {renderList(
                medicinalUses.health_benefits,
                <Heart size={18} className="text-green-500" />,
                'Health Benefits',
                'bg-green-50',
                'border-green-200'
            )}

            {renderList(
                medicinalUses.active_compounds,
                <Beaker size={18} className="text-purple-500" />,  // Changed from Flask
                'Active Compounds',
                'bg-purple-50',
                'border-purple-200'
            )}


            {medicinalUses.precautions && medicinalUses.precautions.length > 0 && (
                <div className="p-4 bg-red-50 rounded-lg border border-red-200">
                    <div className="flex items-center gap-2 mb-3">
                        <AlertCircle size={18} className="text-red-600" />
                        <h4 className="font-semibold text-red-800">Precautions</h4>
                    </div>
                    <ul className="space-y-2">
                        {medicinalUses.precautions.slice(0, 3).map((item, index) => (
                            <li key={index} className="text-sm text-red-700">
                                ⚠️ {item}
                            </li>
                        ))}
                    </ul>
                </div>
            )}
        </div>
    );
};

export default MedicinalInfo;
