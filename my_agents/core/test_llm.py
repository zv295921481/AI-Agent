from llm import LLM
from message import Message

messages = [{"role": "user", "content": "你好，请介绍一下你自己。"}]

llm = LLM(provider="")
# response1 = llm.invoke(messages)
# response2 = llm.think(messages)
# print("response1: ",response1)

# for item in response2:
#     print(item, end='', flush=True)
#     pass

print()
message1 = Message(role="user", content="你好，请介绍一下你自己。")
print("message: ", message1)
print("message to_dict: ", message1.to_dict())
