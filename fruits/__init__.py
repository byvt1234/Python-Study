# fruits/__init__.py
from .apple import info as apple_info, func1 as func # func1 명칭 변경
# .apple -> apple.py 호출
from .banana import info as banana_info
# apple.py, banana.py 함추가 이름이 동일하기 때문에 충돌 발생
# 충돌 방지를 위해 as apple_info 명칭 변경


# 예) from fruits import * fruits 파일 전체 호출
# __all__: *로 전체를 호출했을 때 아래 함수만 호출
__all__ = ["apple_info", "banana_info", func]


