import React, { useState } from 'react';
import { ChevronDown, ChevronUp } from 'lucide-react';

const InfoSection = ({ title, icon, children, defaultOpen = false }) => {
    const [isOpen, setIsOpen] = useState(defaultOpen);

    return (
        <div className="bg-white rounded-xl shadow-lg overflow-hidden border border-gray-200">
            <button
                onClick={() => setIsOpen(!isOpen)}
                className="w-full px-6 py-4 flex items-center justify-between hover:bg-gray-50 transition-colors"
            >
                <div className="flex items-center gap-3">
                    <div className="text-primary">
                        {icon}
                    </div>
                    <h3 className="text-lg font-heading font-bold text-gray-800">
                        {title}
                    </h3>
                </div>
                {isOpen ? (
                    <ChevronUp className="text-gray-500" size={20} />
                ) : (
                    <ChevronDown className="text-gray-500" size={20} />
                )}
            </button>

            {isOpen && (
                <div className="px-6 py-4 border-t border-gray-100 bg-gray-50">
                    {children}
                </div>
            )}
        </div>
    );
};

export default InfoSection;
