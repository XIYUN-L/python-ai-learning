# paper-manager
用python 写的论文信息管理命令行程序：增、删、改、查、搜 + json持久化

## 功能

- 添加论文（标题 / 作者 / 年份 / 研究方向）
- 查看全部（编号列表）
- 关键词搜索（标题 / 作者 / 研究方向，不区分大小写）
- 修改论文（回车保留原值）
- 删除论文（y/n 二次确认）
- 数据保存到 `papers.json`，退出重开不丢

## 运行

```bash
cd paper-manager
python main.py
```

无第三方依赖；需要 Python 3.10+。

## 目录结构

```
paper-manager/
├── main.py       # 菜单与交互（add / show / search / update / delete）
├── paper.py      # Paper 类（to_dict / from_dict / __str__）
├── storage.py    # JSON 读写（load_papers / save_papers）
└── papers.json   # 数据文件（运行时自动生成）
```

## 数据格式

```json
[
  {"title": "FedAvg", "authors": "McMahan", "year": 2017, "topic": "联邦学习"}
]
```