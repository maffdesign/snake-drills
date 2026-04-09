import datetime

# 사용자 입력 얻기
# 자료형 변환하기
# input()은 문자열을 반환하므로, int()로 변환하여 정수로 저장합니다.
year:int = int(input("태어난 년도를 입력하세요 (예: 1990): "))
month:int = int(input("태어난 월을 입력하세요 (예: 5): "))
day:int = int(input("태어난 일을 입력하세요 (예: 15): "))

# datetime 모듈을 사용하여 날짜 객체 만들기
birthday:datetime.date = datetime.date(year, month, day)

# 결과 출력하기
if birthday.weekday() == 0:
    dow = "월요일"
elif birthday.weekday() == 1:
    dow = "화요일"
elif birthday.weekday() == 2:
    dow = "수요일"
elif birthday.weekday() == 3:
    dow = "목요일"
elif birthday.weekday() == 4:
    dow = "금요일"
elif birthday.weekday() == 5:
    dow = "토요일"
else:
    dow = "일요일"

print(f"당신은 {dow}에 태어났습니다.")