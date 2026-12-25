from papermanager import Paper

class PreprintPaper(Paper):
    """预印本：多一个 arxiv_id"""
    def __init__(self, title:str,authors,year,topic,arxiv_id):
        super().__init__(title,authors,year,topic)
        self.arxiv_id = arxiv_id
    
    def __str__(self):
        return super().__str__() + f"| arxiv:{self.arxiv_id}"

p = PreprintPaper("FedAvg", "McMahan", 2017, "联邦学习", "1701.00001")
print(p)                # 应显示 ... | arXiv:1701.00001
print(isinstance(p, Paper))        # True
print(isinstance(p, PreprintPaper))  # True

