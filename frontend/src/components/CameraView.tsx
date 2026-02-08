import React, { useRef, useEffect } from 'react';
import { Pose } from '@mediapipe/pose';
import * as cam from '@mediapipe/camera_utils';

const CameraView: React.FC = () => {
    const videoRef = useRef<HTMLVideoElement>(null);
    const canvasRef = useRef<HTMLCanvasElement>(null);
    const wsRef = useRef<WebSocket | null>(null);

    useEffect(() => {
        const pose = new Pose({
            locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/pose/${file}`,
        });

        pose.setOptions({
            modelComplexity: 1,
            smoothLandmarks: true,
            minDetectionConfidence: 0.5,
            minTrackingConfidence: 0.5,
        });

        pose.onResults((results) => {
            if (!canvasRef.current) return;
            const ctx = canvasRef.current.getContext('2d');
            if (!ctx) return;

            // Draw Skeleton
            ctx.clearRect(0, 0, canvasRef.current.width, canvasRef.current.height);
            ctx.drawImage(results.image, 0, 0, canvasRef.current.width, canvasRef.current.height);

            if (results.poseLandmarks) {
                // Simple skeleton drawing logic here
                // (Use mediapipe drawing_utils in real implementation)

                // Send to backend via WS for deep analysis
                if (wsRef.current?.readyState === WebSocket.OPEN) {
                    wsRef.current.send(JSON.stringify({ landmarks: results.poseLandmarks }));
                }
            }
        });

        if (videoRef.current) {
            const camera = new cam.Camera(videoRef.current, {
                onFrame: async () => {
                    await pose.send({ image: videoRef.current! });
                },
                width: 640,
                height: 480,
            });
            camera.start();
        }

        // Connect WebSocket
        wsRef.current = new WebSocket('ws://localhost:8000/ws/live');

        return () => {
            wsRef.current?.close();
        };
    }, []);

    return (
        <div className="relative">
            <video ref={videoRef} className="hidden" />
            <canvas ref={canvasRef} width={640} height={480} className="rounded-lg shadow-xl" />
            <div className="absolute top-4 left-4 bg-black/60 text-white p-2 rounded">
                라이브 분석 중...
            </div>
        </div>
    );
};

export default CameraView;
