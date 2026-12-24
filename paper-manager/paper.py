from typing import Any

class Paper:
    title: str
    authors: str   
    year: int
    topic: str
    def __init__(self: "Paper", title: str, authors: str, year: int, topic: str) -> None:
        self.title = title
        self.authors = authors
        self.year = year
        self.topic = topic
    
    def to_dict(self) -> dict[str, Any]:
        return {
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "topic": self.topic
        }
    @classmethod
    def from_dict(cls, data:dict[str,Any])-> "Paper":
        return cls(
            title=data.get("title"),
            authors=data.get("authors"),
            year=data.get("year"),
            topic=data.get("topic")
        )
    def __str__(self)-> str:
        return f"{self.title} | {self.authors} | {self.year} | {self.topic}"
    
    