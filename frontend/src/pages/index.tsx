import React, { useState } from 'react';
import CameraView from '../components/CameraView';
import UploadSection from '../components/UploadSection';
import ResultDisplay from '../components/ResultDisplay';

export default function Home() {
    const [analysisResult, setAnalysisResult] = useState(null);

    return (
        <main className="min-h-screen bg-slate-900 text-white p-4 md:p-8">
            <header className="mb-12 text-center">
                <h1 className="text-5xl font-extrabold mb-4 bg-gradient-to-r from-green-400 to-blue-500 bg-clip-text text-transparent">
                    SwingTech AI
                </h1>
                <p className="text-slate-400">Advanced Computer Vision for Golf Perfection</p>
            </header>

            <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 max-w-7xl mx-auto">
                {/* Live Analysis Column */}
                <section className="lg:col-span-7 bg-slate-800 p-6 rounded-2xl border border-slate-700 shadow-2xl">
                    <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
                        <span className="w-3 h-3 bg-red-500 rounded-full animate-pulse" />
                        실시간 라이브 피드
                    </h2>
                    <CameraView />
                    <div className="mt-6 p-4 bg-slate-900/50 rounded-lg text-sm text-slate-400 italic">
                        * MediaPipe Pose 엔진이 실시간으로 관절을 추적합니다.
                    </div>
                </section>

                {/* Upload & Analysis Column */}
                <section className="lg:col-span-5 space-y-8">
                    <div className="bg-slate-800 p-6 rounded-2xl border border-slate-700 shadow-xl">
                        <h2 className="text-2xl font-bold mb-6">스윙 분석 센터</h2>
                        <UploadSection onResult={setAnalysisResult} />
                        <ResultDisplay result={analysisResult} />
                    </div>

                    <div className="bg-gradient-to-br from-blue-600/20 to-green-600/20 p-6 rounded-2xl border border-blue-500/20">
                        <h3 className="font-bold mb-2">💡 이용 팁</h3>
                        <p className="text-sm text-slate-400 leading-relaxed">
                            정확한 분석을 위해 카메라를 스윙 정면 또는 측면 3~4m 거리에 설치하세요.
                            밝은 조명 아래서 스윙하면 AI 인식률이 높아집니다.
                        </p>
                    </div>
                </section>
            </div>

            <footer className="mt-16 text-center text-slate-600 text-xs">
                © 2026 SwingTech AI. Powered by FastAPI, MediaPipe & OpenRouter.
            </footer>
        </main>
    );
}
