import datetime

today = datetime.date.today()

# 여러 조건을 한 번에 표현하는 방법으로 `in` 연산자를 사용할 수 있습니다.
if today.weekday() in [5, 6]:
    print("주말이므로 쉴 수 있어요!")