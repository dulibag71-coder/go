import httpx
import os

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

class AICoachService:
    async def generate_feedback(self, metrics: dict):
        """
        OpenRouter를 사용하여 수치 데이터를 인간 친화적인 코칭 피드백으로 변환
        """
        prompt = f"""
        당신은 상급 골프 프로 코치입니다. 다음 스윙 분석 데이터를 보고 초보자도 이해하기 쉽게 피드백을 주세요.
        
        [분석 데이터]
        - 템포: {metrics['tempo']:.2f} (백스윙 대비 다운스윙 비율)
        - 자세 안정성: {metrics['stability_score']}%
        
        [요구사항]
        1. 칭찬할 점 한 가지
        2. 문제점 및 교정 방법 (구체적으로)
        3. 다음 연습 시 목표 설정
        """
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}"},
                json={
                    "model": "openai/gpt-3.5-turbo", # 또는 다른 모델
                    "messages": [{"role": "user", "content": prompt}]
                }
            )
            result = response.json()
            return result['choices'][0]['message']['content']
