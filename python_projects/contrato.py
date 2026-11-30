def validar_name(name):
    sit1 = all(letra.isalpha() or letra == ' ' for letra in  name)
    return sit1

while True:
    name_comp = input('Digite o nome completo: ')

    if validar_name(name_comp):
        break
    else:
        print('Nome invalido!\nNao pode conter numeros e caracteres especiais no nome.Tente novamente!')
        