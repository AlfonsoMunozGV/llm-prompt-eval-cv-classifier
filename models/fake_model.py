from langchain_core.messages import AIMessage


class FakeModel:

    def invoke(self, prompt, config=None, **kwargs):

        return AIMessage(
            content='{"decision": "APTO"}'
        )
