def longest_words(file):
    with open(file, 'r', encoding='utf-8') as f:
        text = f.read()
    import string
    translator = str.maketrans('', '', string.punctuation)
    words = text.translate(translator).split()
    
    max_len = max(len(word) for word in words)
    result = [word for word in words if len(word) == max_len]
    if len(result) == 1:
        print(result[0])
    else:
        print(result)
longest_words('article.txt')

import csv
import time
import datetime

with open('rows_300.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['№', 'Секунда', 'Микросекунда'])
    for i in range(1, 301):
        now = datetime.datetime.now()
        second = now.second
        microsecond = now.microsecond // 1000
        writer.writerow([i, second, microsecond])
        time.sleep(0.01)


def all_divisors(number):
    divisors = []
    i = 1
    while i * i <= number:
        if number % i == 0:
            divisors.append(i)
            if i != number // i:
                divisors.append(number // i)
        i += 1
    return sorted(divisors)
print(all_divisors(6))
print(all_divisors(16))
print(all_divisors(23436))
print(all_divisors(190187200))
print(all_divisors(380457890232))