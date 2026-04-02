"""
실습 2: 거스름돈 계산

물건 가격과 지불 금액을 입력받아 거스름돈을 계산하세요.
거스름돈은 1000원, 500원, 100원 단위로 나눠서 출력합니다.

힌트: //(몫)과 %(나머지)를 활용하세요.
"""

price = int(input("물건 가격: "))
paid = int(input("지불 금액: "))

change = paid - price
print(f"거스름돈: {change}원")
      
# 아래에 1000원, 500원, 100원 개수를 계산하여 출력하세요
#thousand_count = 1000원 개수 구하는 식: 
#change // 1000
thousand_count = change // 1000
#"1000원: 개"형태로 출력
print(f"1000원: {thousand_count}개")
#남은 돈 구하기
rest = change % 1000
#five_hundred_count = 500원 개수 구하는 식:
#rest // 500
five_hundred_count = rest // 500
#"500원: 개"형태로 출력
print(f"500원: {five_hundred_count}개")
#나머지 구하는 식
rest = rest % 500
#hundred_count = 100원 개수 구하는 식:
#rest // 100
hundred_count = rest // 100
#"100원: 개"형태로 출력
print(f"100원: {hundred_count}개")