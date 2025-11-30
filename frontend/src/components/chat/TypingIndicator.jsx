import React from 'react';

const TypingIndicator = () => {
    return (
        <div className="flex gap-3 mb-4">
            {/* Bot Avatar */}
            <div className="flex-shrink-0 w-10 h-10 rounded-full bg-purple-500 flex items-center justify-center">
                <span className="text-white text-sm">🤖</span>
            </div>

            {/* Typing Animation */}
            <div className="bg-gray-100 rounded-2xl rounded-tl-none px-4 py-3 shadow-md">
                <div className="flex gap-1">
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                </div>
            </div>
        </div>
    );
};

export default TypingIndicator;
