from papermanager import Paper, PaperNotFoundError
from papermanager.storage import load_papers, save_papers
from papermanager.service import add_paper, get_paper, search_papers, delete_paper
from typing import Any


papers = [Paper.from_dict(p) for p in load_papers()]  # 加载时论文列表转为对象

def show_papers(papers: list[Paper])-> None:
    """显示所有论文"""
    if not papers:
        print("暂无论文")
        return
    for i, p in enumerate(papers, 1):
        print(f"{i}. {p}")

def update_paper(papers: list[Paper], idx: int)-> None:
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
    save_papers([p.to_dict() for p in papers])  # 保存更新后的论文列表
    print("论文信息已更新。")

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
            add_paper(papers, title, authors, year, topic)
            save_papers([p.to_dict() for p in papers])  # 保存新增后的论文列表
            print(f"已添加：《{title}》（{year}）")
        elif choice == "2":
            show_papers(papers)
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
                save_papers([p.to_dict() for p in papers])  # 保存更新后的论文列表
            except ValueError:
                print("索引无效，无法更新论文。")
                continue            
            except PaperNotFoundError as e:
                print(f"错误：{e}")
        elif choice == "5":
            try:
                idx = int(input("请输入要删除的论文索引：")) - 1
                delete_paper(papers, idx)
                save_papers([p.to_dict() for p in papers])  # 保存删除后的论文列表
            except ValueError:
                print("索引无效，无法删除论文。")
                continue
            except PaperNotFoundError as e:
                print(f"错误：{e}")
        elif choice == "6":
            print("再见")
            break
        else:
            print("无效选择，请输入1/2/3/4/5/6。")

if __name__ == "__main__":
    main()