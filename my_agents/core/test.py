from typing import List

nums = [1, 2, 3, 4, 5]

def test1(list: List[int]):
    for item in list:
        print(item, end=' ', flush=True)
        print()

def test2(list: List[int]):
    for item in list:
        yield(item)

test1(nums)
a = test2(nums)
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print(next(a))
# print()

def f(*args, **kwargs):
    print(args)    # (1, 2, 3)
    print(*args)    # (1, 2, 3)
    print(kwargs)  # {'a': 4, 'b': 5}
    # print(**kwargs)

# f(1, 2, 3, a=4, b=5)


import sys
from typing import Annotated, get_type_hints, get_args
from pydantic import Field

port: Annotated[int, Field(description="端口号")] = 8080

# 获取当前模块的类型注解（传入模块对象，而非 __annotations__ 字典）
hints = get_type_hints(sys.modules[__name__], include_extras=True)

# 获取 Annotated 的参数
for name, typ in hints.items():
    if hasattr(typ, "__metadata__"):
        print(f"{name}: {typ}, metadata={typ.__metadata__}")

def greet(a, b, c):
    print(f"a={a}, b={b}, c={c}")

def test_kwargs(**kwargs):
    print(kwargs)              # {'a': 1, 'b': 2, 'c': 3}
    print(*kwargs)             # a b c   （解包 keys）
    print(*kwargs.values())    # 1 2 3   （解包 values）
    # print(**kwargs)          # TypeError: print() 没有 a/b/c 这些参数
    greet(**kwargs)            # a=1, b=2, c=3   （目标函数能接收这些参数名才行）

test_kwargs(a=1, b=2, c=3)

class Agent:
    species = "bot"        # 类属性
    def __init__(self):
        self.step = 0      # 实例属性

a = Agent()

print(a.__dict__)        # {'step': 0}          ← 只有实例属性
print(Agent.__dict__)    # 一堆方法 + 'species'  ← 类的命名空间

from typing import Annotated, Literal, Optional
from pydantic import BaseModel, Field, ValidationError

Action = Literal["search", "calculate", "write_report"]

class AgentState(BaseModel):
    # ③ 可变默认值 → default_factory
    messages: Annotated[list[str], Field(default_factory=list, description="对话历史")]
    plan: list[str] = Field(default_factory=list)
    current_step: int = 0
    # ② 可能没有 → Optional / | None
    last_action: Action | None = None

    def next(self, action: Action, msg: str) -> "AgentState":
        # ① 改的是「实例自己的 __dict__」，类上的 FieldInfo 纹丝不动
        self.last_action = action
        self.current_step += 1
        self.messages.append(msg)
        return self

# ---- 模拟 LLM 输出进来 ----
raw = {"messages": ["搜索北京天气"], "current_step": "2", "last_action": "search"}
state = AgentState.model_validate(raw)      # ② 脏 dict → 干净实例，"2" 自动变 int

state.next("calculate", "2+2")
print(state.__dict__)        # 值全在实例 __dict__ 里
print(state.model_dump())    # {'messages': [...], 'plan': [], 'current_step': 3, 'last_action': 'calculate'}
print(AgentState.model_fields["current_step"])  # FieldInfo(...) ← 类上永远是说明书（v2 存在 model_fields 里）
# print(AgentState.__dict__["current_step"])  # FieldInfo(...) ← 类上永远是说明书（v2 存在 model_fields 里）


class Agent:
    model = "gpt-4o-mini"        # 类属性

    def __init__(self, model):
        self.model = model       # 实例属性（进 __dict__，你问过的那个）

    @classmethod
    def default(cls):
        print("cls =", cls)
        return cls(cls.model)    # ← cls() 就是造一个当前类的实例

a = Agent.default()
print()
print("a.__dict__ =", a.__dict__)
print("a =", a)
print("a.model =", a.model)        # gpt-4o-mini
print("Agent.default() =", Agent.default())  # ✅ 类直接调，不用先 new 一个实例
print("Agent.default().model =", Agent.default().model)  # gpt-4o-mini


def greet(name, greeting="你好"):
    print(f"{greeting}，{name}")

greet("小明")            # 你好，小明      ← 不传，用默认
greet("小明", "哈喽")     # 哈喽，小明      ← 传，用传的
greet("小红", greeting = "你好1")     # 你好1，小红      ← 传，用传的，类属性
