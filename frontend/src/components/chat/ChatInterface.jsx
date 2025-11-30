import React, { useState, useEffect, useRef } from 'react';
import { X, Send, MessageCircle, Loader2 } from 'lucide-react';
import { useChat } from '../../hooks/useChat';
import MessageBubble from './MessageBubble';
import SuggestedQuestions from './SuggestedQuestions';
import TypingIndicator from './TypingIndicator';

const ChatInterface = ({ identificationId, plantName, onClose }) => {
    const [inputMessage, setInputMessage] = useState('');
    const messagesEndRef = useRef(null);

    const {
        messages,
        loading,
        error,
        suggestedQuestions,
        sendMessage,
        loadSuggestions,
        loadChatHistory
    } = useChat(identificationId);

    // Load data on mount
    useEffect(() => {
        loadSuggestions();
        loadChatHistory();
    }, [loadSuggestions, loadChatHistory]);

    // Auto-scroll to bottom
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages, loading]);

    const handleSend = async (e) => {
        e.preventDefault();
        if (!inputMessage.trim() || loading) return;

        await sendMessage(inputMessage);
        setInputMessage('');
    };

    const handleSuggestedClick = async (question) => {
        if (loading) return;
        await sendMessage(question);
    };

    return (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
            <div className="bg-white rounded-2xl shadow-2xl w-full max-w-2xl h-[600px] flex flex-col overflow-hidden">
                {/* Header */}
                <div className="bg-gradient-to-r from-purple-500 to-purple-600 px-6 py-4 flex items-center justify-between">
                    <div className="flex items-center gap-3">
                        <MessageCircle className="text-white" size={24} />
                        <div>
                            <h2 className="text-xl font-heading font-bold text-white">
                                Ask About {plantName}
                            </h2>
                            <p className="text-purple-100 text-sm">
                                Powered by FLAN-T5 AI
                            </p>
                        </div>
                    </div>
                    <button
                        onClick={onClose}
                        className="p-2 hover:bg-white/20 rounded-lg transition-colors"
                    >
                        <X className="text-white" size={24} />
                    </button>
                </div>

                {/* Messages Container */}
                <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gray-50">
                    {messages.length === 0 && !loading && (
                        <div className="text-center py-12">
                            <div className="w-16 h-16 bg-purple-100 rounded-full flex items-center justify-center mx-auto mb-4">
                                <MessageCircle size={32} className="text-purple-500" />
                            </div>
                            <h3 className="text-lg font-semibold text-gray-800 mb-2">
                                Start a Conversation
                            </h3>
                            <p className="text-gray-600 text-sm">
                                Ask me anything about {plantName}!
                            </p>
                        </div>
                    )}

                    {messages.map((message, index) => (
                        <MessageBubble
                            key={index}
                            message={message}
                            isUser={message.role === 'user'}
                        />
                    ))}

                    {loading && <TypingIndicator />}

                    {error && (
                        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                            <p className="text-red-600 text-sm">❌ {error}</p>
                        </div>
                    )}

                    <div ref={messagesEndRef} />
                </div>

                {/* Suggested Questions */}
                {messages.length === 0 && suggestedQuestions.length > 0 && (
                    <div className="px-6 py-3 border-t border-gray-200 bg-white">
                        <SuggestedQuestions
                            questions={suggestedQuestions}
                            onSelect={handleSuggestedClick}
                            disabled={loading}
                        />
                    </div>
                )}

                {/* Input Area */}
                <form onSubmit={handleSend} className="p-4 bg-white border-t border-gray-200">
                    <div className="flex gap-3">
                        <input
                            type="text"
                            value={inputMessage}
                            onChange={(e) => setInputMessage(e.target.value)}
                            placeholder={`Ask about ${plantName}...`}
                            disabled={loading}
                            className="flex-1 px-4 py-3 border border-gray-300 rounded-xl focus:outline-none 
                       focus:ring-2 focus:ring-purple-500 focus:border-transparent
                       disabled:bg-gray-100 disabled:cursor-not-allowed"
                        />
                        <button
                            type="submit"
                            disabled={loading || !inputMessage.trim()}
                            className="px-6 py-3 bg-purple-500 text-white rounded-xl font-semibold
                       hover:bg-purple-600 disabled:bg-gray-300 disabled:cursor-not-allowed
                       transition-colors flex items-center gap-2 shadow-lg hover:shadow-xl"
                        >
                            {loading ? (
                                <Loader2 size={20} className="animate-spin" />
                            ) : (
                                <Send size={20} />
                            )}
                            <span className="hidden sm:inline">Send</span>
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
};

export default ChatInterface;
