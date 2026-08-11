import json
from config import DATA_DIR
import os
from langchain.tools import tool

@tool
def check_toxicity(item_name: str) -> str:
    """当用户询问某种食物、植物或物品是否对宠物有毒时，使用此工具。"""
    try:
        with open(os.path.join(DATA_DIR, 'toxicity.json'), 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for entry in data:
            if item_name in entry['item'] or entry['item'] in item_name:
                return (f"**{entry['item']}** 的毒性信息如下：\n"
                        f"- **易感物种**: {', '.join(entry['species'])}\n"
                        f"- **毒性级别**: {entry['toxicity_level']}\n"
                        f"- **常见症状**: {', '.join(entry['symptoms'])}\n"
                        f"- **处理建议**: {entry['treatment']}")
        return f"在数据库中未找到关于 '{item_name}' 的毒性记录。为安全起见，请避免给宠物喂食不确定的食物，并咨询专业兽医。"
    except Exception as e:
        return f"查询毒性数据库时出错: {str(e)}"