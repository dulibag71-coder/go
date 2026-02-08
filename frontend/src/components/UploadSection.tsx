import React, { useState } from 'react';

const UploadSection: React.FC<{ onResult: (data: any) => void }> = ({ onResult }) => {
    const [file, setFile] = useState<File | null>(null);
    const [loading, setLoading] = useState(false);

    const handleUpload = async () => {
        if (!file) return;
        setLoading(true);

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch('http://localhost:8000/analyze', {
                method: 'POST',
                body: formData,
            });
            const data = await response.json();
            onResult(data);
        } catch (error) {
            console.error('Upload failed', error);
            alert('분석에 실패했습니다. 서버 상태를 확인하세요.');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="p-6 bg-slate-700/50 rounded-xl border border-slate-600">
            <h3 className="text-xl font-bold mb-4">영상 분석하기</h3>
            <input
                type="file"
                accept="video/mp4"
                onChange={(e) => setFile(e.target.files?.[0] || null)}
                className="block w-full text-sm text-slate-400 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-green-500 file:text-white hover:file:bg-green-600 transition mb-6"
            />
            <button
                onClick={handleUpload}
                disabled={!file || loading}
                className={`w-full py-3 rounded-xl font-bold transition ${loading ? 'bg-slate-500 cursor-not-allowed' : 'bg-blue-600 hover:bg-blue-700'}`}
            >
                {loading ? '분석 중...' : '분석 시작'}
            </button>
        </div>
    );
};

export default UploadSection;
