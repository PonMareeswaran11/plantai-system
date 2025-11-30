import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const apiClient = axios.create({
    baseURL: API_BASE_URL,
    timeout: 30000,
    headers: {
        'Content-Type': 'application/json'
    }
});

// Test backend connection
export const testBackendConnection = async () => {
    try {
        const response = await apiClient.get('/health');
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.message
        };
    }
};

// Plant identification
export const identifyPlant = async (imageFile, onUploadProgress) => {
    try {
        const formData = new FormData();
        formData.append('image', imageFile);

        const response = await apiClient.post('/identify', formData, {
            headers: {
                'Content-Type': 'multipart/form-data'
            },
            onUploadProgress: (progressEvent) => {
                if (onUploadProgress) {
                    const percentCompleted = Math.round(
                        (progressEvent.loaded * 100) / progressEvent.total
                    );
                    onUploadProgress(percentCompleted);
                }
            }
        });

        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Get identification by ID
export const getIdentification = async (identificationId) => {
    try {
        const response = await apiClient.get(`/identification/${identificationId}`);
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Get identification history
export const getHistory = async (limit = 20, offset = 0) => {
    try {
        const response = await apiClient.get('/history', {
            params: { limit, offset }
        });
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Ask question about plant
export const askQuestion = async (identificationId, question) => {
    try {
        const response = await apiClient.post('/qa', {
            identification_id: identificationId,
            question: question
        });
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Get chat history
export const getChatHistory = async (identificationId) => {
    try {
        const response = await apiClient.get(`/chat/${identificationId}`);
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Get suggested questions
export const getSuggestedQuestions = async (identificationId) => {
    try {
        const response = await apiClient.get(`/suggested-questions/${identificationId}`);
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Get model info
export const getModelInfo = async () => {
    try {
        const response = await apiClient.get('/model-info');
        return { success: true, data: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.error || error.message
        };
    }
};

// Helper to get image URL
export const getImageUrl = (imageUrl) => {
    if (!imageUrl) return null;
    if (imageUrl.startsWith('http')) return imageUrl;
    return `http://localhost:5000${imageUrl}`;
};

export default apiClient;
