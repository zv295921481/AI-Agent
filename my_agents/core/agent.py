from abc import ABC, abstractmethod
from message import Message
from llm import LLM
from config import Config

class Agent(ABC):
    """智能体基础类"""
    
    def __init__(
      self,
      name: str,
      llm: LLM,
      system_prompt: str | None = None,
      config: Config | None = None,
    ):
      self.name = name
      self.llm = llm
      self.system_prompt = system_prompt
      self.config = config or Config()
      self.history: list[Message] = []
    
    @abstractmethod
    def run(self, input_text: str, **kwargs) -> str:
      """运行智能体"""
      pass
    
    def add_message(self, message: Message):
      """添加消息到历史记录"""
      self.history.append(message)
    
    def get_history(self) -> list[Message]:
      """获取历史记录"""
      return self.history.copy()
    
    def clear_history(self):
      """清空历史记录"""
      self.history.clear()
    
    def __str__(self) -> str:
        return f"Agent(name={self.name}, provider={self.llm.provider})"

    def __repr__(self) -> str:
        return self.__str__()



