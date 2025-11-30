import { useState, useCallback } from 'react';
import { askQuestion, getSuggestedQuestions, getChatHistory } from '../services/api';

export const useChat = (identificationId) => {
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const [suggestedQuestions, setSuggestedQuestions] = useState([]);
    const [error, setError] = useState(null);

    // Load suggested questions
    const loadSuggestions = useCallback(async () => {
        if (!identificationId) return;

        try {
            const result = await getSuggestedQuestions(identificationId);
            if (result.success) {
                setSuggestedQuestions(result.data.questions);
            }
        } catch (err) {
            console.error('Error loading suggestions:', err);
        }
    }, [identificationId]);

    // Load chat history
    const loadChatHistory = useCallback(async () => {
        if (!identificationId) return;

        try {
            const result = await getChatHistory(identificationId);
            if (result.success && result.data.chat_exists) {
                const conversation = result.data.chat.conversation.map(msg => ({
                    role: msg.role,
                    content: msg.message,
                    timestamp: msg.timestamp
                }));
                setMessages(conversation);
            }
        } catch (err) {
            console.error('Error loading chat history:', err);
        }
    }, [identificationId]);

    // Send a message
    const sendMessage = useCallback(async (question) => {
        if (!question.trim() || !identificationId) return;

        // Add user message immediately
        const userMessage = {
            role: 'user',
            content: question,
            timestamp: new Date().toISOString()
        };

        setMessages(prev => [...prev, userMessage]);
        setLoading(true);
        setError(null);

        try {
            const result = await askQuestion(identificationId, question);

            if (result.success) {
                // Add AI response
                const aiMessage = {
                    role: 'assistant',
                    content: result.data.answer,
                    timestamp: result.data.timestamp
                };

                setMessages(prev => [...prev, aiMessage]);
            } else {
                setError(result.error);
                // Remove user message on error
                setMessages(prev => prev.slice(0, -1));
            }
        } catch (err) {
            setError(err.message);
            // Remove user message on error
            setMessages(prev => prev.slice(0, -1));
        } finally {
            setLoading(false);
        }
    }, [identificationId]);

    // Clear chat
    const clearChat = useCallback(() => {
        setMessages([]);
        setError(null);
    }, []);

    return {
        messages,
        loading,
        error,
        suggestedQuestions,
        sendMessage,
        loadSuggestions,
        loadChatHistory,
        clearChat
    };
};
