class Paper:
    def __init__(self, title, authors, year, topic):
        self.title = title
        self.authors = authors
        self.year = year
        self.topic = topic
    
    def to_dict(self):
        return {
            "title": self.title,
            "authors": self.authors,
            "year": self.year,
            "topic": self.topic
        }
    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get("title"),
            authors=data.get("authors"),
            year=data.get("year"),
            topic=data.get("topic")
        )
    def __str__(self):
        return f"{self.title} | {self.authors} | {self.year} | {self.topic}"
    
    