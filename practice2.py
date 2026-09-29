# 메뉴판(메뉴명, 가격)
menu = {
"아메리카노": 3000,
"카페라떼": 4000,
"바닐라라떼": 4500,
"레몬에이드": 4200,
"치즈케이크": 5500,
"쿠키": 2000
}

orders = {} # 주문내역 저장 딕셔너리


while True:
    text = input("(메뉴/주문/주문완료)중 선택해주세요")
    match text:
        case '메뉴':
            print('===메뉴판===')   # 메뉴판 출력
            for name, price in menu.items():
                print(f"{name} : {price}원") # 메뉴 이름과 가격 출력

        case '주문':  # 주문 모드
            print('주문 모드를 시작합니다')
            while True:
                order1 = input('메뉴를 입력해주세요(종료 입력 시 종료)') 
                
                if order1 == '종료':
                    print('주문 모드를 종료합니다')
                    break

                if order1 not in menu:  # 메뉴판에 없는 메뉴 입력시 다시 입력받기(continue)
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
total = 0   # 총 금액, 할인 금액을 0으로 설정
discount = 0

for name, count in orders.items():
    price = menu[name] * count
    total += price

    print(f'{name} {count}개 : {price}원')


if total >= 30000:
    discount = int(total * 0.1)


print(f'상품금액{total}')
print(f'할인금액{discount}')
print(f'최종금액{total - discount}')