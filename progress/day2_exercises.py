papers = [
    {"title": "FedAvg",  "authors": "McMahan", "year": 2017, "topic": "联邦学习"},
    {"title": "FedProx", "authors": "Li",      "year": 2020, "topic": "联邦学习"},
    {"title": "FedPMKD", "authors": "Zhang",   "year": 2022, "topic": "知识蒸馏"},
]

# 第一问
name='kilig'
age=24
is_student=True

print(f"我是{name}，今年{age}，学生身份是{is_student}")
print(type(name))
print(type(age))
print(type(is_student))
# 第二问
s = "McMAhan, Smith, 张三"

s.split(", ")
print(s.split(", "))
print(s.split(", ")[0] + " " + str(len(s.split(", "))))

# 第三问
s =" Federated Learning "
print(s.strip().lower())
print(len(s.strip().upper().split()))    

# 第四问
titles = ["Fedavg", "FedProx", "FedBN"]
titles.append("FedPMKD")
print(len(titles))
print(titles[0],titles[-1])
titles.sort()
print(titles)

# 第五问
years = [2017, 2019, 2021, 2023]
print([y for y in years if y > 2020])
for y in years:
    if y > 2020:
        print(y)

# 第六问
print(papers[0]["title"])
print(papers[0].get("doi","暂无"))

# 第七问
for key in papers[0]:
    print(f"{key}: {papers[0][key]}")
    
for key in papers[0]:
    print(f"{key}: {papers[0].get(key)}")
    
# 第八问
topics = ["联邦学习","隐私计算","联邦学习"]
print(set(topics))
print(set(topics))
print(len(set(topics)))

# 第九问
for dict in papers:
    print(f"{papers.index(dict) + 1}. {dict['title']} ({dict['year']}) [{dict['topic']}]")
for i, dict in enumerate(papers,1):
    print(f"{i}. {dict['title']} ({dict['year']}) [{dict['topic']}]")
for dict in papers:
    if dict['year'] >= 2020:
        print(f"{dict['title']}")
        
# 第十问
years = 0
for dict in papers:
    years +=dict["year"]
print(f"总和{years}")
print(f"平均值{years/len(papers):.2f}")