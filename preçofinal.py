def calcular_preco_com_desconto():
    """
    Calcula o preço final de um produto após aplicar um desconto percentual.
    O programa interage com o usuário para obter os valores e exibe o resultado formatado.
    """
    print("--- Calculadora de Preço com Desconto ---")

    # 1. Interação com o usuário (Obter e validar Preço Original)
    while True:
        try:
            preco_original = float(input("Digite o preço original do produto (R$): "))
            if preco_original >= 0:
                break
            else:
                print("O preço deve ser um valor não negativo.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para o preço.")

    # 2. Interação com o usuário (Obter e validar Porcentagem de Desconto)
    while True:
        try:
            porcentagem_desconto = float(input("Digite a porcentagem de desconto (ex: 15 para 15%): "))
            if 0 <= porcentagem_desconto <= 100:
                break
            else:
                print("A porcentagem deve estar entre 0 e 100.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para a porcentagem.")

    # 3. Cálculo do Desconto e Preço Final

    # Converte a porcentagem para um fator decimal
    fator_desconto = porcentagem_desconto / 100

    # a - Cálculo do valor do desconto
    valor_desconto = preco_original * fator_desconto

    # b - Determinar o novo preço após o desconto
    preco_final = preco_original - valor_desconto
    
    # c - Formatação (Arredondamento para 2 casas decimais)
    # Embora o cálculo de float já seja preciso aqui, é bom garantir o arredondamento
    valor_desconto_formatado = round(valor_desconto, 2)
    preco_final_formatado = round(preco_final, 2)

    # 4. Exibição do Resultado formatado
    print("\n==================================")
    print("RESUMO DO CÁLCULO")
    print(f"Preço Original:        R$ {preco_original:.2f}")
    print(f"Desconto Aplicado:     {porcentagem_desconto:.2f}%")
    print("-" * 34)
    print(f"Valor do Desconto:     R$ {valor_desconto_formatado:.2f}")
    print(f"Preço Final:           R$ {preco_final_formatado:.2f}")
    print("==================================")

# Executa o programa
if __name__ == "__main__":
    calcular_preco_com_desconto()