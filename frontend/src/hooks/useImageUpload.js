import { useState, useCallback } from 'react';

export const useImageUpload = () => {
    const [selectedImage, setSelectedImage] = useState(null);
    const [previewUrl, setPreviewUrl] = useState(null);
    const [error, setError] = useState(null);

    const handleImageSelect = useCallback((file) => {
        // Validate file
        if (!file) {
            setError('No file selected');
            return false;
        }

        // Check file type
        const validTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp'];
        if (!validTypes.includes(file.type)) {
            setError('Please select a valid image file (JPG, PNG, WEBP)');
            return false;
        }

        // Check file size (16MB max)
        const maxSize = 16 * 1024 * 1024;
        if (file.size > maxSize) {
            setError('File size must be less than 16MB');
            return false;
        }

        // Create preview URL
        const preview = URL.createObjectURL(file);

        setSelectedImage(file);
        setPreviewUrl(preview);
        setError(null);

        return true;
    }, []);

    const clearImage = useCallback(() => {
        if (previewUrl) {
            URL.revokeObjectURL(previewUrl);
        }
        setSelectedImage(null);
        setPreviewUrl(null);
        setError(null);
    }, [previewUrl]);

    return {
        selectedImage,
        previewUrl,
        error,
        handleImageSelect,
        clearImage
    };
};
