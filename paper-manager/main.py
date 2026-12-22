import storage

papers = storage.load_papers()

def add_paper(title, authors, year, topic):
    """添加论文到列表中"""
    paper = {
        "title": title,
        "authors": authors,
        "year": year,
        "topic": topic
    }
    papers.append(paper)
    storage.save_papers(papers)
    return paper

def show_papers():
    """显示所有论文"""
    if not papers:
        print("暂无论文")
        return
    for i, paper in enumerate(papers, 1):
        print(f"{i}. {paper['title']} | {paper['authors']} | {paper['year']} | {paper['topic']}")


def main():
    """主函数，提供论文管理功能"""
    print("= 论文管理 v0 =")
    print("1. 添加论文")
    print("2. 查看全部")
    print("3. 退出")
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
            print("再见")
            break
        else:
            print("无效选择，请输入1/2/3")
            
if __name__ == "__main__":
    main()