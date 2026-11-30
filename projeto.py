 # Aula - uc Programaçao de Aplicativos

# Mensagem de Boas Vindas
print("== Meu Primeiro Programa ==")

# Variavel com uma mensagem
mensagem = "Olá, mundo!"
print(mensagem)

# Solicitando o nome de usuario
nome = input("Digite o seu nome: ")

# Exibindo saudaçao personalizada
print("Bem-Vindo(a),", nome, "!\n\n barra n para soltar uma linha \n")
print("Você acabou de escrever  seu primeiro programa de python!")

# --- Desafio: Calculos Simples ---
print("\n--- Calculadora Basica ---")

num1 = float(input("Digite o primeiro número:"))
num2 = float (input("Digite o segundo número:"))


soma = num1 + num2 
subtracao = num1 - num2
multiplicacao = num1 * num2

print(f"Soma: {num1} + {num2} = {soma}")
print(f"subtracao: {num1} - {num2} = {subtracao}")
print(f"multiplicacao: {num1} * {num2} = {multiplicacao}")
