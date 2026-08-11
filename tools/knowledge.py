from langchain.tools import tool
import os
from config import DATA_DIR

@tool
def search_pet_knowledge(query: str) -> str:
    """搜索本地宠物基础知识库（涵盖疫苗、驱虫、日常护理、行为学等）。"""
    try:
        with open(os.path.join(DATA_DIR, 'pet_knowledge.txt'), 'r', encoding='utf-8') as f:
            content = f.read()
            
        # 这里用简单的关键字检索模拟RAG，实际生产环境可替换为Chroma/FAISS向量检索
        paragraphs = content.split('\n\n')
        results = []
        for p in paragraphs:
            # 简单的分词/关键词匹配逻辑
            keywords = query.replace('？', '').replace('?', '').split()
            if any(kw in p for kw in keywords) or query in p:
                results.append(p.strip())
                
        if results:
            return "\n\n".join(results)
        else:
            return "本地知识库暂无完全匹配的信息。但我（AI）可以根据我的大模型知识为您解答，请直接询问。"
    except Exception as e:
        return f"读取知识库失败: {str(e)}"