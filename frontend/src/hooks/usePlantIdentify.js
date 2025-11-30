import { useState } from 'react';
import { identifyPlant } from '../services/api';

export const usePlantIdentify = () => {
    const [loading, setLoading] = useState(false);
    const [progress, setProgress] = useState(0);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const identify = async (imageFile) => {
        setLoading(true);
        setProgress(0);
        setError(null);
        setResult(null);

        try {
            const response = await identifyPlant(imageFile, (percent) => {
                setProgress(percent);
            });

            if (response.success) {
                setResult(response.data);
                return response.data;
            } else {
                setError(response.error);
                throw new Error(response.error);
            }
        } catch (err) {
            setError(err.message);
            throw err;
        } finally {
            setLoading(false);
        }
    };

    const reset = () => {
        setLoading(false);
        setProgress(0);
        setResult(null);
        setError(null);
    };

    return {
        identify,
        loading,
        progress,
        result,
        error,
        reset
    };
};
