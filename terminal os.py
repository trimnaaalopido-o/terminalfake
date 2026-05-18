import math

print("=== TERMINAL OS ===")

while True:

    comando = input("\n<system42> Digite um comando: ")

    # HELP
    if comando == 'help':
        print("Comandos disponíveis:")
        print("help - Exibe os comandos disponíveis.")
        print("neofetch - Exibe informações do sistema.")
        print("echo - Repete um texto.")
        print("calc - Faz contas simples.")
        print("calchelp - Exibe as operações disponíveis.")
        print("clear - Limpa a tela.")
        print("exit - Encerra o terminal.")

    # ECHO
    elif comando == 'echo':
        echo = input("<system42> echo: ")
        print(echo)

    # CALCULADORA
    elif comando == 'calc':

        num1 = float(input("<system42> Digite o primeiro número: "))
        num2 = float(input("<system42> Digite o segundo número: "))

        operacao = input(
            "<system42> Digite a operação ('calchelp' para ver as operações): "
        )

        # SOMA
        if operacao == '+':
            resultado = num1 + num2
            print(resultado)

        # SUBTRAÇÃO
        elif operacao == '-':
            resultado = num1 - num2
            print(resultado)

        # MULTIPLICAÇÃO
        elif operacao == '*':
            resultado = num1 * num2
            print(resultado)

        # DIVISÃO
        elif operacao == '/':
            resultado = num1 / num2
            print(resultado)

        else:
            print("Operação inválida")

    # CALCHELP
    elif comando == 'calchelp':
        print("Soma: +")
        print("Subtração: -")
        print("Multiplicação: *")
        print("Divisão: /")

    # CLEAR
    elif comando == 'clear':
        print("\033c", end="")
        print("=== TERMINAL OS ===")

    # NEOFETCH
    elif comando == 'neofetch':

        print(r"""
████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗         ██████╗ ███████╗
╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║        ██╔═══██╗██╔════╝
   ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║        ██║   ██║███████╗
   ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║        ██║   ██║╚════██║
   ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██╗╚██████╔╝███████║
   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝ ╚═════╝ ╚══════╝
""")

        print("Terminal.OS         Kernel: Bibux")
        print("Versão 0.001        Shell: system42")
        print("Desenvolvedor: eu   Licença: MIT")

    # EXIT
    elif comando == 'exit':
        print("Encerrando o terminal...")
        break

    # COMANDO INVÁLIDO
    else:
        print("Comando inválido. ('help' para ver todos os comandos disponíveis)")