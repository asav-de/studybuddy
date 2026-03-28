from dataclasses import dataclass

# Task 10.1 # Task 10.1 # Task 10.1
print("Task 10.1 # Task 10.1 # Task 10.1")


@dataclass
class Book:
    title: str 
    author: str
    pages: int
    is_read: bool = False
    
    
    def summary(self) -> str:
        read: str = "[not been read]"
        if self.is_read:
            read = "[been read]"
        result: str = f" {self.title} by {self.author} ({self.pages}pag.) {read}"
        return result

english = Book("English for beginner", "Oxford", 365, False)
german = Book("German for job", "GmbH", 200, True)
alphabet = Book("From A to Z", "Michael Jackson", 25, False)

print(f"{english}\n{german}\n{alphabet}")
print(english.summary())