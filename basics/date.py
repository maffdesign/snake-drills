import datetime

# 오늘 날짜 가져오기
today:datetime.datetime = datetime.datetime.now()

# 타입 확인하기 - datetime.datetime은 datetime 라이브러리의 datetime 클래스입니다.
# 라이브러리란 코드를 재사용하기 쉽게 모아놓은 것입니다. datetime 라이브러리는 날짜와 시간을 다루는 기능을 제공합니다.
# 클래스란 객체를 만들기 위한 설계도입니다. datetime.datetime은 날짜와 시간을 모두 포함하는 클래스로, 오늘 날짜와 시간을 나타내는 객체를 만들 수 있습니다.
# 객체란 클래스에서 만들어진 실체입니다. today는 datetime.datetime 클래스에서 만들어진 객체로, 오늘 날짜와 시간을 나타냅니다.
# date란 날짜를 나타내는 클래스입니다. datetime 라이브러리에는 date 클래스도 있지만, datetime 클래스는 date 클래스의 기능을 포함하고 있습니다. 따라서 today는 datetime.datetime 클래스의 객체이지만, 날짜 정보도 포함하고 있습니다.
print(type(today))

# 출력하기
print(f'오늘 날짜는 {today}입니다.')
print(f'지금 시각은{today.hour}시 {today.minute}분입니다.')