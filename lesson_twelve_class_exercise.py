class Card: 
    def __init__(self, question: str, answer: str) -> None:
        self.question = question
        self.answer = answer
    def check_answer(self, user_answer: str) -> bool:
        return user_answer == self.answer

card = Card("Столица Германии?", "Берлин")

print(card.check_answer("Берлин"))
print(card.check_answer("Мюнхен"))