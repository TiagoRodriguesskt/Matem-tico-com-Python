import os

arquivos = [f for f in os.listdir() if f.endswith(".py")]

if not arquivos:
    print("Nenhum scripts Python encontrado.")
else:
    print("Scripts disponíveis:")
    for arquivo in arquivos:
        print("-", arquivo)

    while True:
        nome = input("\nDigite o nome do script: ")

        if nome in arquivos:
            tamanho = os.path.getsize(nome)
            print(f"\nO arquivo '{nome}' tem {tamanho} bytes.")
            break
        else:
            print("Arquivo não encontrado. Tente novamente!")
