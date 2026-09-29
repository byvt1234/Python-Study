# 메뉴판(메뉴명, 카테고리, 가격)
menus = {
"아메리카노": ("음료", 3000),
"라떼": ("음료", 4000),
"레몬에이드": ("음료", 4200),
"쿠키": ("디저트", 2000),
"케이크": ("디저트", 5000),
"마카롱": ("디저트", 2500)
}

orders = {} # 주문내역 저장 딕셔너리


while True:
    text = input("(메뉴/주문/주문완료)중 선택해주세요")
    match text:
        case '메뉴':
            print('===메뉴판===')   # 메뉴판 출력
            for name, (category, price) in menus.items(): # 튜플 언패킹 한번 더 사용

                print(f"{name} : ({category}/{price})원") # 메뉴 이름과 가격 출력

        case '주문':  # 주문 모드
            print('주문 모드를 시작합니다')
            while True:
                order1 = input('메뉴를 입력해주세요(종료 입력 시 종료)') 
                
                if order1 == '종료':
                    print('주문 모드를 종료합니다')
                    break

                if order1 not in menus:  # 메뉴판에 없는 메뉴 입력시 다시 입력받기(continue)
                    print('없는 메뉴입니다')
                    continue

                order2 = int(input('수량을 입력하세요'))
                if order2 <= 0:              # 수량이 1 미만이면 다시 입력받기(continue)
                    print('수량은 1개이상 입력해주세요')
                    continue

                orders[order1] = orders.get(order1, 0) + order2 # oreders{}에 메뉴 및 총 금액을 저장

                print(f"{order1} {order2}개 주문 완료")

        case '주문완료':
            break

        case _:
            print('잘못된 입력입니다')

print('===최종 주문 내역===')
drink_total = 0
dessert_total = 0
total = 0
discount = 0

for name, count in orders.items():
    # 카테고리, 가격 추출
    price = menus[name][1]
    category = menus[name][0]
    # 해당 메뉴의 매출
    sales = price * count

    print(f'{name} {count}개 : ({category}/{price})원')
    
    # 카테고리별 매출 누적
    if category == "음료":
        drink_total += sales
    else:
        dessert_total += sales

    # 총 금액 누적
    total = drink_total + dessert_total

# 총 금액이 3만원 이상이면 10% 할인
if total >= 30000:
    discount = int(total * 0.1)

print("\n=== 카테고리별 매출 ===")
print(f"음료 매출 : {drink_total}원")
print(f"디저트 매출 : {dessert_total}원")

if drink_total > dessert_total:
    print("음료 매출이 더 높습니다.")
elif dessert_total > drink_total:
    print("디저트 매출이 더 높습니다.")
else:
    print("음료와 디저트 매출이 동일합니다.")

print(f'\n전체 금액 : {total}원')
print(f'할인 금액 : {discount}원')
print(f'최종 금액 : {total - discount}원')