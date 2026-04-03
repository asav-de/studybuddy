from dataclasses import dataclass, asdict

# Task 10.1 # Task 10.1 # Task 10.1
print("Task 10.1 # Task 10.1 # Task 10.1")


@dataclass
class Book:
    title: str 
    author: str
    pages: int
    is_read: bool = False
    
    
    def summary(self) -> str:
        read = "[been read]" if self.is_read else "[not been read]"
        result: str = f" {self.title} by {self.author} ({self.pages}pag.) {read}"
        return result

english: Book = Book("English for beginner", "Oxford", 365, False)
german: Book = Book("German for job", "GmbH", 200, True)
alphabet: Book = Book("From A to Z", "Michael Jackson", 25, False)

print(f"{english}\n{german}\n{alphabet}")
print(english.summary())

@dataclass
class Stats:
    attempts: int = 0
    correct: int = 0
    
    def percent(self) -> float:
        return 0.0 if self.attempts == 0 else self.correct/self.attempts * 100
    
@dataclass
class Card:
    front: str
    back: str
    
first_card: Card = Card(front= "How are you?", back= "Как твои дела?")
second_card: Card = Card(front= "I dont know", back= "Я не знаю")
third_card: Card = Card(front= "Have a good day", back= "Хорошего тебе дня")

cards: list[Card] = [first_card, second_card, third_card]

for card in cards:
    print(asdict(card))