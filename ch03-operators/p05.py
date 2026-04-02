"""
실습 5: BMI 계산기

키(cm)와 몸무게(kg)를 입력받아 BMI를 계산하세요.

BMI 공식: 몸무게(kg) / 키(m)의 제곱
주의: 키는 cm로 입력받지만, 공식에서는 m 단위를 사용합니다.

힌트: cm → m 변환은 / 100, 제곱은 ** 2를 사용합니다.
"""

height = int(input("키(cm)를 입력하세요: "))
weight = int(input("몸무게(kg)를 입력하세요: "))

# 아래에 BMI를 계산하여 출력하세요
# 1. 키 출력
print(f"키: {height}cm")
# 2. 몸무게 출력
print(F"몸무게: {weight}kg")
# 3. BMI 출력
# 3-1. 키 cm->m바꾸기 #키 / 100
height_m = height / 100
# 3-2. BMI계산: 몸무게 / (키** 2)
print(f"BMI: {weight / (height_m ** 2)}")
