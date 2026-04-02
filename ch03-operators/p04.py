"""
실습 4: 합격 판정

시험 점수를 입력받아 합격 조건을 판정하세요.
비교 연산자와 논리 연산자를 사용합니다.

[합격 조건]
- 점수가 60점 이상이고 100점 이하
"""

score = int(input("시험 점수: "))

# 아래에 합격 여부를 판정하여 출력하세요
#점수 출력
print(f"점수: {score}")
#점수가 60 이상이면 True, 아니면 False 나오는 식
above_60 = score >= 60 
#"60점 이상인가? True"형태로 출력
print(f"60점 이상인가? {above_60}")
#점수가 100 이하면 True, 아니면 False 나오는 식
below_100 = score <= 100
#"100점 이하인가? True"형태로 출력
print(f"100점 이하인가? {below_100}")
#60점 이상이고(and) 100점 이하이면 True, 아니면 False 나오는 식
is_pass = above_60 and below_100
#"합격 조건 충족: True"형태로 출력
print(f"합격 조건 충족: {is_pass}")


