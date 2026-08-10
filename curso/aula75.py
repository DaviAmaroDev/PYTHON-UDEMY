"""
Exercicio
Crie funções que duplicam, triplicam e quadruplicam o valor recebido como parâmetro e retorne o resultado.
"""

valor = int(input("Digite um valor: "))

def multiplicacao():
    print("Escolha um fator de multiplicação:")
    print("1 - Duplicar")
    print("2 - Triplicar")
    print("3 - Quadruplicar")
    opcao = int(input("Opção: "))
    if opcao == 1:
        resultado = valor * 2
        print(f"O valor duplicado é: {resultado}")
    elif opcao == 2:
        resultado = valor * 3
        print(f"O valor triplicado é: {resultado}")
    elif opcao == 3:
        resultado = valor * 4
        print(f"O valor quadruplicado é: {resultado}")
    else:
        print("Opção inválida!")
        return 0

multiplicacao()