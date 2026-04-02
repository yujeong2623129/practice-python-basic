"""
실습 7: 할인 가격 계산

아래 3개 상품의 원래 가격과 할인율이 주어져 있습니다.
각 상품의 할인 가격을 계산하고, 총 결제 금액을 구하세요.

힌트: 할인 가격 = 원래 가격 * (1 - 할인율)
      총액은 += 연산자로 누적합니다.
"""

total = 0

# 상품 1: 노트북 1200000원, 10% 할인
price1 = 1200000
discount1 = 0.1
# 상품 2: 마우스 35000원, 20% 할인
price2 = 35000
discount2 = 0.2

# 상품 3: 키보드 55000원, 15% 할인
price3 = 55000
discount3 = 0.15

# 아래에 각 상품의 할인 가격을 계산하고 총액을 구하세요

# 상품 1 할인 가격: price1 * (1 - discount1)
discounted_price1 = price1 * (1 - discount1)
# 상품 2 할인 가격: price2 * (1 - discount2)
discounted_price2 = price2 * (1 - discount2)
# 상품 3 할인 가격: price3 * (1 - discount3)
discounted_price3 = price3 * (1 - discount3)

# 총액 계산 : discounted_price1 + discounted_price2 + discounted_price3 
total = discounted_price1 + discounted_price2 + discounted_price3 

# 결과값 출력
# 노트북: 1080000원
# 마우스: 28000원
# 키보드: 46750원
# 총 결제 금액: 1154750원 형태 #int() 사용해 정수로 변환
print(f"노트북: {int(discounted_price1)}원")
print(f"마우스: {int(discounted_price2)}원")
print(f"키보드: {int(discounted_price3)}원")
print(f"총 결제 금액: {int(total)}원")
