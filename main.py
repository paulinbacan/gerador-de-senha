

# PROJETO: SEGURANCA DIGITAL
# MATEMATICA DAS SENHAS

# Funcao para analisar uma senha
def analisar_senha(senha):

    tamanho = len(senha)

    maiuscula = False
    minuscula = False
    numero = False
    simbolo = False

    # Verificando os caracteres da senha
    for caractere in senha:

        if caractere.isupper():
            maiuscula = True

        elif caractere.islower():
            minuscula = True

        elif caractere.isdigit():
            numero = True

        else:
            simbolo = True

    # Calculando a quantidade de caracteres possiveis
    quantidade = 0

    if maiuscula:
        quantidade = quantidade + 26

    if minuscula:
        quantidade = quantidade + 26

    if numero:
        quantidade = quantidade + 10

    if simbolo:
        quantidade = quantidade + 32

    # Calculando as possibilidades matematicas
    possibilidades = quantidade ** tamanho

    print("\n===== RESULTADO DA ANALISE =====")

    print("Tamanho da senha:", tamanho)
    print("Caracteres disponiveis:", quantidade)
    print("Possibilidades matematicas:", possibilidades)

    # Classificando a senha
    if tamanho < 8:
        print("Nivel de seguranca: FRACO")

    elif tamanho < 12:
        print("Nivel de seguranca: MEDIO")

    elif quantidade >= 62:
        print("Nivel de seguranca: FORTE")

    else:
        print("Nivel de seguranca: BOM")

    # Sugestoes para melhorar a senha
    print("\nSugestoes:")

    if tamanho < 12:
        print("- Aumente o tamanho da senha.")

    if not maiuscula:
        print("- Utilize letras maiusculas.")

    if not minuscula:
        print("- Utilize letras minusculas.")

    if not numero:
        print("- Adicione numeros.")

    if not simbolo:
        print("- Adicione simbolos.")


# Funcao principal do programa
def menu():

    print("==============================")
    print("       SEGURANCA DIGITAL")
    print("    A MATEMATICA DAS SENHAS")
    print("==============================")

    while True:

        print("\nEscolha uma opcao:")
        print("1 - Analisar senha")
        print("2 - Entender a matematica")
        print("3 - Sair")

        opcao = input("\nDigite sua escolha: ")

        if opcao == "1":

            senha = input("Digite uma senha para analisar: ")

            if senha == "":
                print("Digite uma senha valida.")

            else:
                analisar_senha(senha)

        elif opcao == "2":

            print("\n===== MATEMATICA DAS SENHAS =====")

            print("Formula: P = C elevado a N")

            print("P = Quantidade de possibilidades")
            print("C = Quantidade de caracteres")
            print("N = Tamanho da senha")

            print("\nExemplo:")

            caracteres = 62
            tamanho = 8

            resultado = caracteres ** tamanho

            print("62 elevado a 8 =", resultado)

        elif opcao == "3":

            print("Programa encerrado!")
            break

        else:

            print("Opcao invalida! Tente novamente.")


# Iniciando o programa
menu()
