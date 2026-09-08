from services.llm_provider import LLMProvider

class LLMService():
    def __init__(self, provider: LLMProvider):
        self._provider = provider

    async def generate (self, prompt:str)->str:

        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        return await self._provider.generate(prompt)

    