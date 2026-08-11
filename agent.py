from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from config import OPENAI_API_KEY, OPENAI_MODEL, OPENAI_API_BASE

# 导入自定义工具
from tools.toxicity import check_toxicity
from tools.feeding import calculate_feeding_amount
from tools.symptom import symptom_decision_tree
from tools.knowledge import search_pet_knowledge
from memory.pet_memory import PetMemoryManager

class PetCareAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=OPENAI_API_KEY, 
            base_url=OPENAI_API_BASE,
            model=OPENAI_MODEL,
            temperature=0.3
        )
        self.tools = [
            check_toxicity, 
            calculate_feeding_amount, 
            symptom_decision_tree, 
            search_pet_knowledge
        ]
        self.db_manager = PetMemoryManager()
        
        # 将 System Prompt 定义为 SystemMessage 对象
        self.system_prompt = SystemMessage(content="""你是一个专业、富有同理心的宠物护理助手 (PetCare Agent)。
你的职责是解答主人的疑问，提供喂养建议，分析疾病症状并提供初步建议。
在必要时，你必须强调自己不是代替执业兽医的工具，重症请务必建议就医。

如果有当前宠物的档案信息（Pet Profile Context），请在对话中个性化地称呼并结合体重、年龄等信息进行回答。""")

        # 使用列表管理对话历史，第一条固定为系统提示词
        self.chat_history = [self.system_prompt]
        self.max_history_rounds = 5  # 记住最近 5 轮对话
        
        self.agent_executor = self._build_agent()

    def _build_agent(self):
        # 移除引发报错的 state_modifier 参数，只传入基础的 llm 和 tools
        return create_react_agent(self.llm, self.tools)

    def chat(self, user_input: str, current_pet_name: str = "") -> str:
        # 尝试注入宠物档案上下文
        pet_context = "用户尚未提供具体宠物档案。"
        if current_pet_name:
            profile = self.db_manager.get_pet_profile(current_pet_name)
            if profile:
                pet_context = (f"名字: {profile['pet_name']}, 物种: {profile['species']}, "
                               f"年龄: {profile['age']}个月, 体重: {profile['weight_kg']}kg, "
                               f"病史: {profile['medical_history']}")

        # 组合当前输入
        combined_input = f"【当前宠物信息】：{pet_context}\n\n【用户问题】：{user_input}"
        
        # 将用户输入存入历史 (使用 HumanMessage)
        self.chat_history.append(HumanMessage(content=combined_input))
        
        # 控制历史记录长度
        # 每轮包含 Human 和 AI 两条，所以保留 max_history_rounds * 2 条
        # +1 是为了永远保留列表第 0 个位置的 SystemMessage
        max_messages = self.max_history_rounds * 2
        if len(self.chat_history) > max_messages + 1:
            # 切片拼接：保留首个系统提示词 + 截取最后面指定的轮数
            self.chat_history = [self.chat_history[0]] + self.chat_history[-max_messages:]

        # 调用 Agent
        response = self.agent_executor.invoke({"messages": self.chat_history})
        
        # 提取 AI 的最后一条回复内容
        ai_reply = response["messages"][-1].content
        
        # 将 AI 回复存入历史 (使用 AIMessage)
        self.chat_history.append(AIMessage(content=ai_reply))

        return ai_reply