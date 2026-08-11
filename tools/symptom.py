from langchain.tools import tool

@tool
def symptom_decision_tree(symptoms: str) -> str:
    """当用户描述宠物的疾病症状（如呕吐、腹泻、发烧）时，使用此工具进行初步评估。"""
    symptoms = symptoms.lower()
    
    # 红色警报（需要立即就医）
    red_flags = ['抽搐', '呼吸困难', '尿血', '无法排尿', '吐血', '便血', '昏迷', '眼球震颤', '持续呕吐超过3次']
    for flag in red_flags:
        if flag in symptoms:
            return f"⚠️ 紧急警报：检测到严重症状（{flag}）！请立即停止居家观察，即刻送往最近的24小时宠物医院！"
            
    # 橙色警报（观察并在24小时内就医）
    orange_flags = ['发烧', '嗜睡', '绝食超过24小时', '拉稀超过2次', '单次呕吐伴随精神萎靡']
    for flag in orange_flags:
        if flag in symptoms:
            return f"⚠️ 警告：宠物出现了不适症状（{flag}）。请密切观察，如果症状在接下来的12-24小时内没有好转，或出现恶化，请尽快预约兽医。"
            
    # 绿色警报（常规居家观察）
    return "宠物目前描述的症状较为轻微（如单次软便、偶尔打喷嚏精神尚可）。建议断食断水观察4-6小时，注意保暖。若症状自行消失则无需过度紧张，若反复出现请联系兽医。"