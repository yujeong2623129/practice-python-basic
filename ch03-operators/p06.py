"""
실습 6: 시간 변환

초(seconds)를 입력받아 시, 분, 초로 변환하여 출력하세요.

힌트: //(몫)과 %(나머지)를 사용합니다.
      1시간 = 3600초, 1분 = 60초
"""

seconds = int(input("초를 입력하세요: "))
# 입력한 초 출력 "3725초" 형식
print(f"{seconds}초")
# 아래에 시, 분, 초로 변환하여 출력하세요
# 시 변환식: seconds // 3600
hours = seconds // 3600
# 시 변환 후 나머지(rest) 구하기 : seconds % 3600
rest = seconds % 3600
# 분 변환식: rest // 60
minutes = rest // 60
# 초 변환식 == 분 변환 후 나머지(rest) 구하기 : rest % 60
seconds = rest % 60
# 실행결과 출력하기 
# 시, 분, 초 변환값 출력 "= 1시간 2분 5초" 형식
print(f"= {hours}시간 {minutes}분 {seconds}초")

