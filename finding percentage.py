if __name__ == '__main__':
    n = int(input())
    student = {}
    for _ in range(n):
       val = input().split()
      # print(val)
       name = val[0]
       score = list(map(float, val[1:]))
       student[name] = score
    print(student)
    username = input()
    userscore = student[username]
    print(userscore)
    avg = sum(userscore) / len(userscore)
    print(avg)


