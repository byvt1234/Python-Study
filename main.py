# main.py
# 👉 if __name__ == "__main__": 블록은 실행되지 않음
import fruit # fruit.py 파일을 부른다
# from fruits import apple_info, banana_info, func1 # __init__.py에서 호출
# from fruits.apple import func1
from fruits import *

fruit.print_fruit("사과")

result = fruit.add_quantity(10, 5)
print(result)

apple = fruit.Fruit("사과", 10) # fruit 파일 안의 Fruit 클래스 호출
apple.print_info()

print('*' * 30)
print(apple_info())
print(banana_info())
print(func())