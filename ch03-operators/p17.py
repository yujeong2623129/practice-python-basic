"""
실습 17: 점수 처리 프로그램

국어, 영어, 수학 점수를 입력받아 아래 작업을 수행하세요.

[지시사항]
1. 각 점수를 변수에 저장
2. 다중 대입으로 과목명을 한 줄에 저장
3. total = 0으로 초기화
4. +=를 사용하여 총점 계산
5. 평균 계산 후 출력
"""

# 아래에 코드를 작성하세요
# 국어, 영어, 수학 점수 받기
kor = int(input("국어: "))
eng = int(input("영어: "))
math = int(input("수학: "))

# 다중 대입으로 과목명 저장
sub1, sub2, sub3 = "국어", "영어", "수학"

# 총점 초기화
total = 0
# 총점 계산
total += kor
total += eng
total += math

# 평균 계산
average = total / 3

# 과목명, 과목별 점수, 총점, 평균값 출력
print("과목:", sub1, sub2, sub3)
print("국어:", kor)
print("영어:", eng)
print("수학:", math)
print("총점:", total)
print("평균:", average)
