line = open('Пример 1.txt').readline().strip()

# Метод двух указателей

left = 0
max_len = 0

for right in range(len(line)):
    # Раздел проверки знаков
    if line[right] in '+*':
        if right == left or line[right - 1] in '*+':
            left = right + 1
    # Раздел проверки цифр
    elif line[right].isdigit():
        if right > left and line[right - 1] == '0' and (right - 1 == left or line[right - 2] in '*+'):
            left = right
        max_len = max(max_len, right - left + 1)
    else:
        left = right + 1

print(max_len)

# Обрабатываемые ситуации
# 10+0+1