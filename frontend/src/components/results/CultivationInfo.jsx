import React from 'react';

const CultivationInfo = ({ cultivation }) => {
    if (!cultivation || Object.keys(cultivation).length === 0) {
        return (
            <p className="text-gray-600 text-sm">
                Cultivation information not available.
            </p>
        );
    }

    const renderList = (items, title) => {
        if (!items || items.length === 0) return null;

        return (
            <div className="mb-4">
                <h4 className="font-semibold text-gray-800 mb-2">{title}</h4>
                <ul className="space-y-2">
                    {items.slice(0, 3).map((item, index) => (
                        <li key={index} className="flex items-start gap-2 text-sm text-gray-600">
                            <span className="text-primary mt-1">•</span>
                            <span>{item}</span>
                        </li>
                    ))}
                </ul>
            </div>
        );
    };

    return (
        <div className="space-y-4">
            {renderList(cultivation.growing_conditions, '🌱 Growing Conditions')}
            {renderList(cultivation.propagation, '🌿 Propagation Methods')}
            {renderList(cultivation.care_tips, '💡 Care Tips')}

            {/* Individual fields */}
            {cultivation.soil_requirements && (
                <div className="p-3 bg-amber-50 rounded-lg border border-amber-200">
                    <p className="text-sm text-gray-700">
                        <strong>Soil:</strong> {cultivation.soil_requirements}
                    </p>
                </div>
            )}
        </div>
    );
};

export default CultivationInfo;
