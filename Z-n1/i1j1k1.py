nums = "0123456789abcdefghijklmnopqrstuvwxyz"
start_osnov = int(input("start base: "))
num = int(input("number = "), start_osnov)
end_osnov = int(input("end base: "))

def from_ten(num, end_osnov):
  if num == 0 or end_osnov == 10:
    return num
  res = ""
  while num > 0:
    res += nums[num % end_osnov]
    num //= end_osnov
  return str(res)[::-1]
print(from_ten(num, end_osnov))

