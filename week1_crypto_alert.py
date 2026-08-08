def judge_price_status(change_rate):
    if change_rate >= 5:
        return "급등"
    elif change_rate >0:
        return "상승"
    elif change_rate == 0:
        return "보합"
    elif change_rate > -5:
        return "하락"
    else:
        return "급락"
    


# 입력
coin_name = input("암호화폐 이름을 입력하세요: ")
current_price_text = input("현재 가격을 입력하세요: ")
change_rate_text = input("등락률을 정수로 입력하세요: ")

# 처리
# TODO 1: current_price_text를 정수로 변환하세요.
current_price = int(current_price_text)


# TODO 2: change_rate_text를 정수로 변환하세요.
change_rate = int(change_rate_text)

# TODO 3: judge_price_status()를 호출해 결과를 status에 저장하세요.
status = judge_price_status(change_rate)

# 출력
print(f"{coin_name} 현재 가격: {current_price}원")
print(f"등락률: {change_rate}%")
print(f"가격 상태: {status}")

if status == "급등":
    print("주의!")
if status == "급락":
    print("주의!")
