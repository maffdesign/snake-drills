import random

# 1. 플레이어 이름 입력
p1_name: str = input('첫 번째 플레이어 이름: ')
p2_name: str = input('두 번째 플레이어 이름: ')

# 2. 첫 번째 플레이어의 턴 (주사위 2개)
p1_d1: int = random.randrange(1, 7)
p1_d2: int = random.randrange(1, 7)
p1_total: int = p1_d1 + p1_d2

# 3. 두 번째 플레이어의 턴 (주사위 2개 - 여기서 새로 던져야 함!)
p2_d1: int = random.randrange(1, 7)
p2_d2: int = random.randrange(1, 7)
p2_total: int = p2_d1 + p2_d2

# 4. 결과 출력
print(f'🎲 {p1_name}님: {p1_d1} + {p1_d2} = {p1_total}')
print(f'🎲 {p2_name}님: {p2_d1} + {p2_d2} = {p2_total}')