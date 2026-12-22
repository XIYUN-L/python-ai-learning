import storage
import paper

papers = [paper.Paper.from_dict(p) for p in storage.load_papers()]  # 加载时论文列表转为对象

def add_paper(title, authors, year, topic):
    """添加论文到列表中"""
    p = paper.Paper(title, authors, year, topic)
    papers.append(p)
    storage.save_papers([p.to_dict() for p in papers])  # 保存前转为字典列表
    return p

def show_papers():
    """显示所有论文"""
    if not papers:
        print("暂无论文")
        return
    for i, p in enumerate(papers, 1):
        print(f"{i}. {p}")

def search_papers(papers, keyword):
    """在 标题/作者/研究方向 里查找 keyword（不区分大小写），返回匹配的 Paper 列表"""
    keyword_lower = keyword.lower()
    return [p for p in papers if keyword_lower in p.title.lower() or keyword_lower in p.authors.lower() or keyword_lower in p.topic.lower()]


def main():
    """主函数，提供论文管理功能"""
    print("= 论文管理 v0 =")
    print("1. 添加论文")
    print("2. 查看全部")
    print("3. 搜索论文")
    print("4. 退出")
    while True:
        choice = input("请选择：")
        if choice == "1":
            title = input("标题：")
            authors = input("作者：")
            year = int(input("年份："))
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
            print("再见")
            break
        else:
            print("无效选择，请输入1/2/3/4。")
            
if __name__ == "__main__":
    main()