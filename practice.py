# 좌석 예약 관리 프로그램

seats = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2', 'C3']
reserved = []


while True:
    user_num1 = int(input("1: 좌석예약, 2: 예약 취소, 3: 예약현황보기, 4: 프로그램종료"))
    available_seats = [n for n in seats] # 리스트 컴프리헨션을 이용한 예약 가능 좌석 목록 저장
    match user_num1:
        case 1:
            
            print("예약 가능 좌석 목록")
            print(available_seats)
            user_num2 = input('원하는 좌석을 입력하세요: ').upper()
            if user_num2 in available_seats:
                reserved.append(user_num2)
                seats.remove(user_num2)
                print(f'{reserved} 좌석 예약 완료')

            elif user_num2 in reserved:
                print(f'{user_num2}은 이미 예약된 좌석입니다.')

            else:
                print(f'{user_num2}은 없는 좌석입니다.')
        
        case 2:
            print(f'현재 예약된 좌석 목록입니다.{reserved}')
            cancel_num = input('예약 취소할 좌석 번호를 입력하세요: ').upper()
            if cancel_num in reserved:
                print(f'{cancel_num} 취소 완료')
                available_seats.append(cancel_num)
                reserved.remove(cancel_num)

            elif cancel_num in available_seats:
                print(f'{cancel_num}은 예약되지 않은 좌석입니다.')

            else:
                print(f'{cancel_num}은 없는 좌석입니다.')

        case 3:
            print(f'현재 예약된 좌석 목록입니다.{reserved}')
            print('현재 예약된 좌석 수: ', len(reserved))
            print('남은 좌석 수:', len(available_seats))
            print(f'예약 가능한 좌석 목록 입니다.{available_seats}')

        case 4:
            print('프로그램 종료')
            print(f'최종 예약 현황{reserved}')
            print('최종 예약 좌석 수', len(reserved))
            break

        case _:
            print('잘못된 메뉴입니다. 다시 입력해주세요')


