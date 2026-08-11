from langchain.tools import tool

@tool
def calculate_feeding_amount(weight_kg: float, pet_type: str, activity_level: str) -> str:
    """计算宠物的每日卡路里需求和喂食量。
    参数:
    weight_kg (float): 宠物体重（公斤）
    pet_type (str): 'dog' (狗) 或 'cat' (猫)
    activity_level (str): 'low' (低运动量/绝育), 'normal' (正常运动量), 'high' (高运动量/幼宠)
    """
    # 基础代谢率 (Resting Energy Requirement, RER)
    # RER = 70 * (weight_kg ^ 0.75)
    rer = 70 * (weight_kg ** 0.75)
    
    multiplier = 1.0
    if pet_type.lower() in ['dog', '狗']:
        if activity_level == 'low': multiplier = 1.6
        elif activity_level == 'normal': multiplier = 2.0
        elif activity_level == 'high': multiplier = 3.0
    elif pet_type.lower() in ['cat', '猫']:
        if activity_level == 'low': multiplier = 1.2
        elif activity_level == 'normal': multiplier = 1.4
        elif activity_level == 'high': multiplier = 2.5
    else:
        return "只能计算狗或猫的喂食量。"

    der = rer * multiplier # Daily Energy Requirement
    
    return (f"根据体重 {weight_kg}kg 和活动水平 '{activity_level}' 计算：\n"
            f"- 基础代谢率 (RER): 约 {int(rer)} 千卡/天\n"
            f"- 每日能量需求 (DER): 约 {int(der)} 千卡/天\n"
            f"*(注：具体喂食克数请用该能量需求除以您购买的宠物粮包装上的热量密度(大卡/克)进行换算。)*")