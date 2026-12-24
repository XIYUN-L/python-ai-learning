import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent       # 当前 storage.py 所在文件夹
DATA_FILE = BASE_DIR / "papers.json"             # 拼出绝对路径

def load_papers()-> list[dict[str, Any]]:

    """从JSON文件加载论文列表"""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    
def save_papers(papers: list[dict[str, Any]]) -> None:
    """将论文列表保存到JSON文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(papers, f, ensure_ascii=False, indent=4)