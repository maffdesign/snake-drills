# 라이브러리 불러오기
import random

# 12면체 주사위 만들기
dice:int = random.randrange(1, 13)

# 출력하기
print(f'12면체 주사위를 던졌습니다. 나온 숫자는 {dice}입니다.')