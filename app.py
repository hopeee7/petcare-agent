import streamlit as st
from agent import PetCareAgent
from memory.pet_memory import PetMemoryManager

st.set_page_config(page_title="🐾 PetCare Agent 智能宠物管家", layout="wide")

# 初始化后端组件 (使用 Session State 保持长连接)
if "agent" not in st.session_state:
    st.session_state.agent = PetCareAgent()
if "db" not in st.session_state:
    st.session_state.db = PetMemoryManager()
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 侧边栏：宠物档案管理 ---
with st.sidebar:
    st.header("📝 我的宠物档案")
    
    pet_name = st.text_input("宠物昵称", value="旺财")
    species = st.selectbox("物种", ["狗", "猫", "其他"])
    age = st.number_input("年龄 (个月)", min_value=1, max_value=300, value=24)
    weight = st.number_input("体重 (kg)", min_value=0.1, max_value=100.0, value=12.5)
    history = st.text_area("过往病史/备注", value="无重大病史，健康")
    
    if st.button("保存/更新档案"):
        st.session_state.db.update_pet_profile(
            owner="当前用户", 
            name=pet_name, 
            species=species, 
            age=age, 
            weight=weight, 
            history=history
        )
        st.success(f"{pet_name} 的档案已同步至记忆库！")
        
    st.divider()
    st.markdown("""
    **功能提示：**
    - 询问毒性："猫咪能吃百合花吗？"
    - 计算喂食："帮我算下我家狗的喂食量" (会自动读取左侧体重)
    - 症状诊断："狗狗今天吐了两次黄水，有点没精神"
    - 日常知识："幼猫什么时候打疫苗？"
    """)

# --- 主界面：聊天交互 ---
st.title("🐾 PetCare Agent 智能宠物管家")
st.write("我是您的AI宠物医生与饲养助理，有任何问题都可以问我！")

# 渲染历史对话
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 用户输入处理
if prompt := st.chat_input("你想了解什么宠物护理问题？"):
    # 1. 记录并显示用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 调用 Agent 并显示回答
    with st.chat_message("assistant"):
        with st.spinner("思考中... 调用专业工具库..."):
            try:
                # 传入当前左侧边栏激活的宠物名字，以便Agent提取上下文
                response = st.session_state.agent.chat(
                    user_input=prompt, 
                    current_pet_name=pet_name
                )
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"处理请求时发生错误: {str(e)}\n\n请检查 OpenAI API 密钥是否正确配置在 config.py 中。")