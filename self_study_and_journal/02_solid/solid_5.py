from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def reply(self, text):
        pass

class OpenAI(LLMProvider):
    def reply(self, text):
        return "OpenAI mock: " + text

class Claude(LLMProvider):
    def reply(self, text):
        return "Claude mock: " + text

class ChatService:
    def __init__(self, provider):
        self.provider = provider

    def reply(self, text):
        return self.provider.reply(text)

if __name__ == "__main__":
    print(ChatService(OpenAI()).reply("Hi"))
    print(ChatService(Claude()).reply("Hi"))
