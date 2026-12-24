import storage
import paper
from typing import Any
import exceptions


papers = [paper.Paper.from_dict(p) for p in storage.load_papers()]  # 加载时论文列表转为对象

def get_paper(papers,idx):
    if idx<0 or idx>= len(papers):
        raise exceptions.PaperNotFoundError(f"没有第{idx+1}篇论文（共{len(papers)}篇）")
    else:
        return papers[idx]

def add_paper(title: str, authors: str, year: int, topic: str) -> paper.Paper:
    """添加论文到列表中"""
    p = paper.Paper(title, authors, year, topic)
    papers.append(p)
    storage.save_papers([p.to_dict() for p in papers])  # 保存前转为字典列表
    return p

def show_papers()-> None:
    """显示所有论文"""
    if not papers:
        print("暂无论文")
        return
    for i, p in enumerate(papers, 1):
        print(f"{i}. {p}")

def search_papers(papers: list[paper.Paper], keyword: str)->list[paper.Paper]:
    """在 标题/作者/研究方向 里查找 keyword（不区分大小写），返回匹配的 Paper 列表"""
    if not keyword: return []
    keyword_lower = keyword.lower()
    return [p for p in papers if keyword_lower in p.title.lower() or keyword_lower in p.authors.lower() or keyword_lower in p.topic.lower()]

def update_paper(papers: list[paper.Paper], idx: int)-> None:
    """更新指定索引的论文信息"""
    p = get_paper(papers, idx)
    print(f"当前论文信息：{p}")
    title = input(f"标题（回车保持不变）：")
    authors = input(f"作者（回车保持不变）：")
    year = input(f"年份（回车保持不变）：")
    topic = input(f"研究方向（回车保持不变）：")
    
    if title:
        p.title = title
    if authors:
        p.authors = authors
    if year:
        try:
            p.year = int(year)
        except ValueError:
            print("年份无效，保持不变。")
    if topic:
        p.topic = topic
    
    storage.save_papers([p.to_dict() for p in papers])  # 保存更新后的论文列表
    print("论文信息已更新。")
    
    
def delete_paper(papers: list[paper.Paper], idx: int)-> None:
    """删除指定索引的论文"""
    p = get_paper(papers, idx)
    confirm = input(f"确认删除《{p.title}》（{p.year}）吗？(y/n)：")
    if confirm.lower() != 'y':
        print("删除已取消。")
        return
    del papers[idx]
    storage.save_papers([p.to_dict() for p in papers])  # 保存更新后的论文列表
    print(f"已删除：《{p.title}》（{p.year}）")


def main()-> None:
    """主函数，提供论文管理功能"""
    print("= 论文管理 v0 =")
    print("1. 添加论文")
    print("2. 查看全部")
    print("3. 搜索论文")
    print("4. 更新论文")
    print("5. 删除论文")
    print("6. 退出")
    while True:
        choice = input("请选择：")
        if choice == "1":
            title = input("标题：")
            authors = input("作者：")
            try:
                year = int(input("年份："))
            except ValueError:
                print("年份无效，无法添加论文。")
                continue
            topic = input("研究方向：")
            add_paper(title, authors, year, topic)
            print(f"已添加：《{title}》（{year}）")
        elif choice == "2":
            show_papers()
        elif choice == "3":
            keyword = input("请输入搜索关键词：")
            results = search_papers(papers, keyword)
            if results:
                print(f"找到 {len(results)} 篇论文：")
                for p in results:
                    print(f"  {p}")
            else:
                print("未找到匹配的论文。")
        elif choice == "4":
            try:
                idx = int(input("请输入要更新的论文索引：")) - 1
                update_paper(papers, idx)
            except ValueError:
                print("索引无效，无法更新论文。")
                continue            
            except exceptions.PaperNotFoundError as e:
                print(f"错误：{e}")
        elif choice == "5":
            try:
                idx = int(input("请输入要删除的论文索引：")) - 1
            except ValueError:
                print("索引无效，无法删除论文。")
                continue
            try:
                delete_paper(papers, idx)
            except exceptions.PaperNotFoundError as e:
                print(f"错误：{e}")
        elif choice == "6":
            print("再见")
            break
        else:
            print("无效选择，请输入1/2/3/4/5/6。")

if __name__ == "__main__":
    main()