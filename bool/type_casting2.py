# 형 변환이 필요한 이유

print("10"+20) # str + int 성립 x
print(int("10")+20) # int + int 성립 o
# str + str or int + int 연결 후 더하기
# 두 항의 타입이 일치하지 않으면 에러.
print("3.14" + 1.1 ) # str + float
print(float("3.14") + 1.1) # float + float

# 100원을 만들고 싶음.
# 두 항을 문자열로 만들기
print(100 + "원")
print(str(100)+"원") # str연결 = 100원
