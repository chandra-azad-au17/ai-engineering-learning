from services.llm_provider import LLMProvider

class FakeLLMProvider(LLMProvider):
    async def generate(self, prompt):
        return ("This is fake LLM response generated"
                "for testing.")