
import math
import string
import secrets

def analisar_senha(senha):
    tamanho = len(senha)

    caracteres = 0

    if any(c.islower() for c in senha):
        caracteres += 26

    if any(c.isupper() for c in senha):
        caracteres += 26

    if any(c.isdigit() for c in senha):
        caracteres += 10

    if any(c in string.punctuation for c in senha):
        caracteres += len(string.punctuation)

    print("\n===== ANÁLISE DA SENHA =====")

    print(f"Tamanho da senha: {tamanho}")
    print(f"Conjunto de caracteres: {caracteres}")

    if caracteres > 0:
        combinacoes = caracteres ** tamanho

        print(f"Possibilidades matemáticas: {combinacoes:,}")

    if tamanho < 8:
        print("Segurança: FRACA")
    elif tamanho < 12:
        print("Segurança: MÉDIA")
    elif caracteres >= 62 and tamanho >= 12:
        print("Segurança: FORTE")
    else:
        print("Segurança: BOA")

    print("\nSugestões:")

    if tamanho < 12:
        print("- Utilize pelo menos 12 caracteres.")

    if not any(c.isupper() for c in senha):
        print("- Adicione letras maiúsculas.")

    if not any(c.islower() for c in senha):
        print("- Adicione letras minúsculas.")

    if not any(c.isdigit() for c in senha):
        print("- Adicione números.")

    if not any(c in string.punctuation for c in senha):
        print("- Adicione símbolos especiais.")


def gerar_senha(tamanho=16):
    caracteres = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    return ''.join(
        secrets.choice(caracteres)
        for _ in range(tamanho)
    )


print("===================================")
print("   SEGURANÇA DIGITAL")
print("   A MATEMÁTICA DAS SENHAS")
print("===================================")

while True:
    print("\n1 - Analisar uma senha")
    print("2 - Gerar uma senha segura")
    print("3 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        senha = input("Digite uma senha para analisar: ")
        analisar_senha(senha)

    elif opcao == "2":
        senha = gerar_senha()
        print("\nSenha gerada:", senha)
        print("Guarde-a em um gerenciador de senhas seguro.")

    elif opcao == "3":
        print("Obrigado por utilizar o programa!")
        break

    else:
        print("Opção inválida!")
