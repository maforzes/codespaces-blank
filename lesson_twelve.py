import json
#логика создания карточек
def create_card(question: str, answer: str) -> dict[str,str]:
    question = question.strip()
    answer = answer.strip()
    if question == "" or answer == "":
        raise ValueError("нужно чтбы был вопрос и ответ")
    return {"question": question, "answer": answer}
cards: list[dict[str, str]] = []

#функция сохр в чсон
def save_cards(cards: list[dict[str, str]]) -> None:
    with open("cards.json", "w", encoding="utf-8") as file:
            json.dump(cards, file, ensure_ascii=False, indent=4)

#функция чтения файлов в чсон
def load_cards() -> list[dict[str, str]]:
    try: 
        with open("cards.json", "r", encoding="utf-8") as data:
            return json.load(data)
    except FileNotFoundError:
        return [] 

#цикл записи вопрос - ответ и карточек
def add_cards():
    cards = load_cards()
    while True :
        user_question = input ("введите вопрос для карточки! (exit чтобы выйти)")
        if user_question == "exit" :
            break
        user_answer = input ("введите ответ для карточки! (exit чтобы выйти)")
        if user_answer == "exit":
            break
        try:
            cards.append(create_card(user_question, user_answer))
        except ValueError as e:
            print (f"Ошибка! {e}")
            continue
        save_cards(cards)

#цикл обучения карточкам 
def study_cards(cards: list[dict[str, str]]) -> None:
    user_score = 0
    for card in cards:
        print(card["question"])
        user_answer = input("Твой ответ: ")
        if user_answer == card["answer"]:
            print("ВЕРНО !!!")
            user_score = user_score + 1 
        else:
            print("неверно")
            print(f"Правильный ответ: {card['answer']}")
    print (f"Количество правильных ответов: {user_score} из {len(cards)}")


#функция показать карточки
def show_saved_cards(cards: list[dict[str, str]]) -> None:
    for card in cards:
        print(card["question"])
        print(card["answer"])

#блок главного меню и логики приложения
cards = load_cards()
while True:
    print("====MEDCARDS====\n")
    user_choice = input("выберите действие :\n1.Создать карточки\n2.Учить существующие карточки\n3.Посмотреть карточки\n4.Выйти\n")
    if user_choice == "1":
        while True:
            question = input("Вопрос(exit чтобы выйти): ")
            if question == "exit":
                break
            answer = input("Ответ на этот вопрос: ")
            if answer == "exit":
                break
            cards.append(create_card(question, answer))
            save_cards(cards)
            if answer == "exit":
                break
            
    elif user_choice == "2":
        study_cards(cards)
        
    elif user_choice == "3":
        ##здесь надо из чсона загрузить карточки и обработать 
        show_saved_cards(cards)
    elif user_choice == "4":
        break
    else:
        print("Выберите число от 1 до 4")