import React from 'react';
import { Sparkles } from 'lucide-react';

const SuggestedQuestions = ({ questions, onSelect, disabled }) => {
    if (!questions || questions.length === 0) return null;

    return (
        <div className="mb-4">
            <div className="flex items-center gap-2 mb-3">
                <Sparkles size={16} className="text-purple-500" />
                <span className="text-sm font-semibold text-gray-700">
                    Suggested Questions
                </span>
            </div>

            <div className="flex flex-wrap gap-2">
                {questions.map((question, index) => (
                    <button
                        key={index}
                        onClick={() => onSelect(question)}
                        disabled={disabled}
                        className={`
              px-4 py-2 rounded-full text-sm font-medium transition-all
              ${disabled
                                ? 'bg-gray-100 text-gray-400 cursor-not-allowed'
                                : 'bg-purple-50 text-purple-700 hover:bg-purple-100 hover:shadow-md'
                            }
              border border-purple-200
            `}
                    >
                        {question}
                    </button>
                ))}
            </div>
        </div>
    );
};

export default SuggestedQuestions;
