def move_disk(towers, from_rod, to_rod):
    disk = towers[from_rod].pop()
    towers[to_rod].append(disk)
    print(f"Перемістити диск з {from_rod} на {to_rod}: {disk}")
    print("Проміжний стан:", towers)


def hanoi(n, from_rod, to_rod, aux_rod, towers):
    if n == 1:
        move_disk(towers, from_rod, to_rod)
        return

    hanoi(n - 1, from_rod, aux_rod, to_rod, towers)
    move_disk(towers, from_rod, to_rod)
    hanoi(n - 1, aux_rod, to_rod, from_rod, towers)


n = int(input("Введіть кількість дисків: "))

towers = {
    "A": list(range(n, 0, -1)),
    "B": [],
    "C": []
}

print("Початковий стан:", towers)

hanoi(n, "A", "C", "B", towers)

print("Кінцевий стан:", towers)
