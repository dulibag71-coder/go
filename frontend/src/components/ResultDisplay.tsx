import React from 'react';

const ResultDisplay: React.FC<{ result: any }> = ({ result }) => {
    if (!result) return null;

    const { metrics, coach_feedback, voice_url } = result;
    const audioRef = React.useRef<HTMLAudioElement | null>(null);

    React.useEffect(() => {
        if (voice_url && audioRef.current) {
            audioRef.current.play().catch(e => console.error("Audio play failed", e));
        }
    }, [voice_url]);

    return (
        <div className="mt-8 space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
            {voice_url && <audio ref={audioRef} src={voice_url} />}
            <div className="grid grid-cols-2 gap-4">
                <div className="p-4 bg-slate-800 rounded-lg border border-slate-700 text-center">
                    <p className="text-sm text-slate-400">스윙 템포</p>
                    <p className="text-3xl font-black text-green-400">{metrics.metrics.tempo_label}</p>
                </div>
                <div className="p-4 bg-slate-800 rounded-lg border border-slate-700 text-center">
                    <p className="text-sm text-slate-400">자세 안정성</p>
                    <p className="text-3xl font-black text-blue-400">{metrics.metrics.stability_score}%</p>
                </div>
            </div>

            <div className="p-6 bg-slate-800 rounded-xl border border-green-500/30">
                <h4 className="text-lg font-bold mb-3 flex items-center gap-2">
                    <span className="text-2xl">🏌️‍♂️</span> AI 코치 피드백
                </h4>
                <div className="text-slate-300 whitespace-pre-wrap leading-relaxed">
                    {coach_feedback}
                </div>
            </div>
        </div>
    );
};

export default ResultDisplay;
