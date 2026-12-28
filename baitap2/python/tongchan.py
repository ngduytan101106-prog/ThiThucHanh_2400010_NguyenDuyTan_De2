tong = 0

for i in range(15):
    n = int(input("Nhap so nguyen thu {}: ".format(i + 1)))

    if n % 2 == 0:
        tong += n

print("Tong cac so chan la:", tong)
