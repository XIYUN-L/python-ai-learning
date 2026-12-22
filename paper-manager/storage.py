import json

DATA_FILE = "papers.json"

def load_papers():
    """从JSON文件加载论文列表"""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def save_papers(papers):
    """将论文列表保存到JSON文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(papers, f, ensure_ascii=False, indent=4)