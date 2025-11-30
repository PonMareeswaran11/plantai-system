import React from 'react';
import { User, Bot, Copy, Check } from 'lucide-react';
import { useState } from 'react';

const MessageBubble = ({ message, isUser }) => {
    const [copied, setCopied] = useState(false);

    const handleCopy = () => {
        navigator.clipboard.writeText(message.content);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000);
    };

    const formatTimestamp = (timestamp) => {
        if (!timestamp) return '';
        const date = new Date(timestamp);
        return date.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    return (
        <div className={`flex gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'} mb-4`}>
            {/* Avatar */}
            <div className={`
        flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center
        ${isUser ? 'bg-primary' : 'bg-purple-500'}
      `}>
                {isUser ? (
                    <User size={20} className="text-white" />
                ) : (
                    <Bot size={20} className="text-white" />
                )}
            </div>

            {/* Message Content */}
            <div className={`flex-1 max-w-[70%] ${isUser ? 'items-end' : 'items-start'}`}>
                <div className={`
          rounded-2xl px-4 py-3 shadow-md
          ${isUser
                        ? 'bg-primary text-white rounded-tr-none'
                        : 'bg-gray-100 text-gray-800 rounded-tl-none'
                    }
        `}>
                    <p className="text-sm leading-relaxed whitespace-pre-wrap">
                        {message.content}
                    </p>
                </div>

                {/* Timestamp and Actions */}
                <div className={`flex items-center gap-2 mt-1 px-2 ${isUser ? 'justify-end' : 'justify-start'}`}>
                    <span className="text-xs text-gray-500">
                        {formatTimestamp(message.timestamp)}
                    </span>

                    {!isUser && (
                        <button
                            onClick={handleCopy}
                            className="text-gray-400 hover:text-gray-600 transition-colors"
                            title="Copy message"
                        >
                            {copied ? (
                                <Check size={14} className="text-green-500" />
                            ) : (
                                <Copy size={14} />
                            )}
                        </button>
                    )}
                </div>
            </div>
        </div>
    );
};

export default MessageBubble;
