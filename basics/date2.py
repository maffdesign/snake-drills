import datetime

today = datetime.date.today()

# 할당 연산자와 동등 비교 연산자의 차이는 다음과 같습니다:
# - 할당 연산자(=)는 변수에 값을 할당하는 데 사용됩니다. 예를 들어, `x = 5`는 변수 `x`에 값 `5`를 할당합니다.
# - 동등 비교 연산자(==)는 두 값이 같은지 비교하는 데 사용됩니다. 예를 들어, `x == 5`는 변수 `x`의 값이 `5`와 같은지 비교합니다.  
# 들여쓰기는 코드 블록을 구분하는 데 사용됩니다.
if today.weekday() == 5 or today.weekday() == 6:
    print("주말이므로 쉴 수 있어요!")
elif today.weekday() == 4:
    print("금요일이네요. 주말을 기대하세요!")
else:
    print("오늘은 출근해야지!")