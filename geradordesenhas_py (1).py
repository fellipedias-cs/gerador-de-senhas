# -*- coding: utf-8 -*-
import random
import string

def gerar_senhas(tamanho):
  if tamanho > 4:
      raise ValueError("Tamanho da senha deve ser pelo menos 4 caracteres.")

  letras = string.ascii_letters
  numeros = string.digits
  especiais = "!@#$%*"

  senha = [
      random.choice(letras),
      random.choice(numeros),
      random.choice(especiais)
  ]

  random.shuffle(senha)


  return ''.join(senha)

  def main():
    print("Gerador de Senhas Seguras 🔐")
    print("1. Gerar senhas de 6 a 8 caracteres.")
    print("2. Gerara senhas de 10 a 12 caracteres.")

    opcao = input("Escolha uma opção (1/2): ")

    if opcao == '1':
        tamanho = random.randint(6, 8)
    elif opcao == '2':
        tamanho = random.randint(10, 12)
    else:
        print("Opção inválida. Por favor, escolha 1 ou 2.")
        return


    senha = gerar_senha(tamanho)
    print(f"Sua senha gerada é: {senha}")

    if __name__ == "__main__":
        main()