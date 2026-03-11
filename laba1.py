#Главная ветка

def task_1():
    s = "Python Programming"
    words = s.split()
    print("Результат 6.1:")
    for word in words:
        print(word)

def task_2():
    s = input("Введите строку для проверки на палиндром: ")
    cleaned = ''.join(ch.lower() for ch in s if not ch.isspace())
    is_palindrome = cleaned == cleaned[::-1]
    print(is_palindrome)

def task_3():
    s = input("Введите строку для удаления повторов: ")
    seen = set()
    result = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            result.append(ch)
    print(''.join(result))

def task_4():
    s = input("Введите строку для поиска самой длинной подстроки без повторов: ")
    longest = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            substring = s[i:j]
            if len(set(substring)) == len(substring):
                if len(substring) > len(longest):
                    longest = substring
            else:
                break
    print(longest)

def task_5():
    s = input("Введите строку для сжатия: ")
    if not s:
        print("")
        return
    compressed = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            compressed.append(s[i - 1] + str(count))
            count = 1
    compressed.append(s[-1] + str(count))
    compressed_str = ''.join(compressed)
    if len(compressed_str) < len(s):
        print(compressed_str)
    else:
        print(s)

def main():
    print("Выберите задание для проверки (1–6):")
    choice = input("Введите номер задания: ").strip()
    if choice == "1":
        task_1()
    elif choice == "2":
        task_2()
    elif choice == "3":
        task_3()
    elif choice == "4":
        task_4()
    elif choice == "5":
        task_5()
    else:
        print("Неверный выбор. Пожалуйста, введите 6.1, 6.2, 6.3, 6.4 или 6.5.")

if __name__ == "__main__":
    main()