def maior(x,y,z):
    if x >= y and x >= z:
        return x
    elif y >= z:
        return y
    else:
        return z

def main():
    x = int(input("Digite o valor x: "))
    y = int(input("Digite o valor y: "))
    z = int(input("Digite o valor z: "))
    print("O maior valor é:",maior(x,y,z))

main()
