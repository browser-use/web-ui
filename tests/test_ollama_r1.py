import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage
from langchain_ollama import ChatOllama

from src.utils.llm_provider import get_llm_model


class TestOllamaR1(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.model = get_llm_model("ollama", model_name="deepseek-r1:14b")

    def test_direct_answer(self):
        answer = AIMessage(content='{"action": []}', response_metadata={"done": True})
        with patch.object(ChatOllama, "invoke", return_value=answer):
            self.assertEqual(self.model.invoke("next step"), answer)

    async def test_separate_reasoning(self):
        answer = AIMessage(content="done", additional_kwargs={"reasoning_content": "plan"})
        with patch.object(ChatOllama, "ainvoke", return_value=answer):
            self.assertEqual(await self.model.ainvoke("next step"), answer)

    async def test_inline_reasoning(self):
        answer = AIMessage(content='<think>plan</think>**JSON Response:**{"action": []}')
        with patch.object(ChatOllama, "ainvoke", return_value=answer):
            result = await self.model.ainvoke("next step")
        self.assertEqual(result.reasoning_content, "plan")
        self.assertEqual(result.content, '{"action": []}')
