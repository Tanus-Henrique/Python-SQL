# lista_de_nomes = []

# def inserir_nome ():
#     Nome = str(input("Digite um Nome"))
#     lista_de_nomes.append(Nome)
#     print(f"Nomes contidos na lista: {lista_de_nomes}")



# def soma (numero1,numero2):
#     resultado = numero1+numero2
#     print(resultado)
#     return resultado


# inserir_nome()
# soma(4,6)

# Preciso criar uma função de soma que o usuario decida quando numeros ele quer somar


# lista  = [1,2,3,4,5,6,7,8,9,0]
# numero_itens_lista = len(lista)
# for x in range (0,numero_itens_lista,1):
#     print(lista[x])



# Agora preciso criar uma logica de somar numeros ate o usuario quirer sair da aplição
# Bora brincar
# Vamo fazer um tratamento para tentar fazer um bglh legal
# numeros = []
# lista_opcao = [1,2]

# def sistema():

#     print("===== Sistema de soma =====")
#     print(f"{4*"="} escolha uma das opções {4*"="}")
#     print("1 - somar")
#     print("2 - Sair")
#     opcao = int(input("digite uma das opções "))


#     while opcao not in lista_opcao:
#         opcao = int(input("digite uma opcao valida "))
    

#     if opcao == 1:
#         print("teste")


#     elif opcao == 2:
#         print("Saida com sucesso")
#         exit()


# sistema()


# numero = 0 
# while numero < 100:
#     print(f"Numero percorrido: {numero}")
#     numero = numero + 1
# # teste do while

# x=1
# while x > 10:
#     x = int(input("Digite um numero"))
#     print("precisa ser um numero maior que 10")



# caixa_agua = 5
# agua = int(input("digite a quantidade de agua que subiu para caixa de agua"))
# while agua < caixa_agua:
#     agua = int(input("digite a quantidade de agua que subiu para caixa de agua"))



# def soma_tudo ():
#     numero = int(input(f"digite o numero:"))
#     if type(numero) is not int:
#         int(input("digite um numero, não é possivel somar textos"))
    


# ========= Desafio do chat =========
# 🔥 Desafio com while:
# Crie um programa que:
# Peça para o usuário digitar números um por vez.
# Continue pedindo até o usuário digitar 0.
# Quando digitar 0, o programa deve mostrar:
# A quantidade de números digitados (sem contar o 0).
# A soma de todos eles.
# A média. 

# lista_numeros = []
# tentativa = 1
# numero = int(input("digite um número: "))
# lista_numeros.append(numero)

# while numero != 0:
#     # tentativa = tentativa + 1
#     tentativa += 1
#     lista_numeros.append(numero)
#     soma = sum(lista_numeros)
#     media = soma/tentativa
#     numero = int(input("digite 0 para sair: "))
    
#     if numero == 0:
#         print(f"Número de tentativas até sair: {tentativa}")
#         print(f"soma total dos numeros digitados: {soma}")
#         print(f"media dos numeros digitados: {media}")





# 🔥 Desafio com for
# Crie um programa que:
# Peça um número inteiro positivo n.
# Use um for para imprimir a tabuada desse número de 1 até 10.
# Ao final, mostre a soma de todos os resultados da tabuada.



    