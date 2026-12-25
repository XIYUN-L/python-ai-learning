from .paper import Paper
from .exceptions import PaperNotFoundError
from .decorators import log_call 


def get_paper(papers: list[Paper], idx: int) -> Paper:
    """取第 idx 篇（0 基）；越界抛 PaperNotFoundError """
    if idx<0 or idx>= len(papers):
        raise PaperNotFoundError(f"没有第{idx+1}篇论文（共{len(papers)}篇）")
    return papers[idx]

@log_call
def add_paper(papers: list[Paper], title: str, authors: str, year: int, topic: str) -> Paper:
    """添加论文到列表中"""
    p = Paper(title, authors, year, topic)
    papers.append(p)
    return p


@log_call
def search_papers(papers: list[Paper], keyword: str)->list[Paper]:
    """在 标题/作者/研究方向 里查找 keyword（不区分大小写），返回匹配的 Paper 列表"""
    if not keyword: return []
    keyword_lower = keyword.lower()
    return [p for p in papers if keyword_lower in p.title.lower() or keyword_lower in p.authors.lower() or keyword_lower in p.topic.lower()]


@log_call    
def delete_paper(papers: list[Paper], idx: int)-> None:
    """删除指定索引的论文"""
    p = get_paper(papers, idx)
    del papers[idx]

