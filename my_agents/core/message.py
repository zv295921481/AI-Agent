from pydantic import BaseModel, Field
from typing import Any, Literal
from datetime import datetime

MessageRole = Literal["user", "assistant", "system", "tool"]

class Message(BaseModel):
  """
  消息类
  """
  
  role: MessageRole
  content: str
  timestamp: datetime = Field(default_factory=datetime.now, description="消息发送时间")
  metadata: dict[str, Any] = Field(default_factory=dict, description="消息元数据")

  def __init__(self, content: str, role: MessageRole, **kwargs):
    super().__init__(
      role=role,
      content=content,
      **{k:v for k,v in kwargs.items() if k not in ["role", "content"]}
    )
  
  def to_dict(self) -> dict[str, Any]:
    """转换为字典格式（OpenAI API格式）"""
    return {
      "role": self.role,
      "content": self.content
    }

  def __str__(self) -> str:
    """
    将消息转换为字符串
    """
    return f"[{self.role}] {self.content}"

