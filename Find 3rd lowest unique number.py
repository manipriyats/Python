if __name__ == '__main__':
    var = []

    for _ in range(int(input())):
        number = int(input())
        var.append(number)

    unique = sorted(set(var))

    print(unique[2])
