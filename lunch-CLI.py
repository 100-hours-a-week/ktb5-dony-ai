import random

foods = []
former_foods = "defualt"
for i in range(1,6):
    food = input(f"기본 음식 {i}을 입력하세요: ")
    if food:
        foods.append(food)
    else: 
        print("음식 이름이 비어있어 추가되지 않았습니다.")

while True:

    print("=====================\n")

    print("1: 입력한 음식 출력 | 2: 랜덤 음식 추천 | 3: 음식 추가 | 4: 음식 삭제 | 0: 종료")
    print("--- 원하는 메뉴를 선택하세요 ---")
    userpick = input()
    print("=====================\n")

    if userpick == "1":
        print("입력한 음식 목록: ")
        if foods:
            for food in foods:
                print(food)
        else:
            print("음식 목록이 비어있습니다. 먼저 음식을 추가해주세요.")    

    elif userpick == "2":
        if foods:
            random_food = random.choice(foods)
            while ((len(foods) > 1) and (random_food == former_foods)):
                random_food = random.choice(foods)
            print(f"랜덤 음식 추천: {random_food}")
            former_foods = random_food
        else:
            print("음식 목록이 비어있습니다. 먼저 음식을 추가해주세요.")

    elif userpick == "3":
        new_food = input("추가할 음식을 입력하세요: ")
        if new_food:
            foods.append(new_food)
            print(f"{new_food}이(가) 음식 목록에 추가되었습니다.")
        else:
            print("음식 이름이 비어있어 추가되지 않았습니다.")

    elif userpick == "4":
        delete_food = input("삭제할 음식을 입력하세요: ")
        if delete_food in foods:
            foods.remove(delete_food)
            print(f"{delete_food}이(가) 음식 목록에서 삭제되었습니다.")
        else:
            print(f"{delete_food}은(는) 음식 목록에 없습니다.")

    elif userpick == "0":
        print("프로그램을 종료합니다.")
        break

    else:
        print("잘못된 입력입니다. 다시 시도해주세요.")