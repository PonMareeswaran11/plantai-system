import React, { useRef, useState } from 'react';
import { Upload, Camera, X } from 'lucide-react';
import { useImageUpload } from '../../hooks/useImageUpload';

const ImageUploader = ({ onImageSelect, onClear }) => {
    const fileInputRef = useRef(null);
    const [isDragging, setIsDragging] = useState(false);
    const { previewUrl, error, handleImageSelect, clearImage } = useImageUpload();

    const handleFileSelect = (e) => {
        const file = e.target.files?.[0];
        if (file && handleImageSelect(file)) {
            onImageSelect(file, URL.createObjectURL(file));
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        setIsDragging(false);

        const file = e.dataTransfer.files?.[0];
        if (file && handleImageSelect(file)) {
            onImageSelect(file, URL.createObjectURL(file));
        }
    };

    const handleDragOver = (e) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => {
        setIsDragging(false);
    };

    const handleClear = () => {
        clearImage();
        if (onClear) onClear();
        if (fileInputRef.current) {
            fileInputRef.current.value = '';
        }
    };

    return (
        <div className="w-full max-w-2xl mx-auto">
            {!previewUrl ? (
                <div
                    onDrop={handleDrop}
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    className={`
            border-4 border-dashed rounded-2xl p-12 text-center cursor-pointer
            transition-all duration-300 ease-in-out
            ${isDragging
                            ? 'border-primary bg-primary/10 scale-105'
                            : 'border-gray-300 hover:border-primary hover:bg-gray-50'
                        }
          `}
                    onClick={() => fileInputRef.current?.click()}
                >
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept="image/*"
                        onChange={handleFileSelect}
                        className="hidden"
                    />

                    <div className="flex flex-col items-center space-y-4">
                        <div className={`
              p-6 rounded-full transition-all duration-300
              ${isDragging ? 'bg-primary text-white scale-110' : 'bg-gray-100 text-primary'}
            `}>
                            <Upload size={48} />
                        </div>

                        <div>
                            <h3 className="text-2xl font-heading font-bold text-gray-800 mb-2">
                                Upload Plant Image
                            </h3>
                            <p className="text-gray-600 mb-4">
                                Drag and drop your plant image here, or click to browse
                            </p>
                            <p className="text-sm text-gray-500">
                                Supports: JPG, PNG, WEBP (Max 16MB)
                            </p>
                        </div>

                        <div className="flex gap-4 mt-6">
                            <button
                                type="button"
                                onClick={(e) => {
                                    e.stopPropagation();
                                    fileInputRef.current?.click();
                                }}
                                className="px-6 py-3 bg-primary text-white rounded-lg font-semibold 
                         hover:bg-primary-dark transition-colors shadow-lg hover:shadow-xl"
                            >
                                Choose File
                            </button>
                        </div>
                    </div>
                </div>
            ) : (
                <div className="relative">
                    <div className="relative rounded-2xl overflow-hidden shadow-2xl">
                        <img
                            src={previewUrl}
                            alt="Selected plant"
                            className="w-full h-auto max-h-96 object-contain bg-gray-100"
                        />

                        <button
                            onClick={handleClear}
                            className="absolute top-4 right-4 p-2 bg-red-500 text-white rounded-full 
                       hover:bg-red-600 transition-colors shadow-lg"
                            title="Remove image"
                        >
                            <X size={24} />
                        </button>
                    </div>

                    <div className="mt-4 p-4 bg-green-50 rounded-lg border border-green-200">
                        <p className="text-green-800 font-semibold flex items-center gap-2">
                            <Camera size={20} />
                            Image selected - Ready to identify!
                        </p>
                    </div>
                </div>
            )}

            {error && (
                <div className="mt-4 p-4 bg-red-50 rounded-lg border border-red-200">
                    <p className="text-red-600 font-semibold">{error}</p>
                </div>
            )}
        </div>
    );
};

export default ImageUploader;
