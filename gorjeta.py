def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    """
    Calcula o valor da gorjeta a ser deixada em um restaurante.

    Parâmetros:
    valor_conta (float): O valor total da conta.
    porcentagem_gorjeta (float): A porcentagem da gorjeta desejada (ex: 10 para 10%).

    Retorna:
    float: O valor da gorjeta calculado.
    """

    # 1. Converter a porcentagem para um valor decimal
    # Se o usuário digita 10, o fator é 0.10
    fator_gorjeta = porcentagem_gorjeta / 100

    # 2. Calcular o valor da gorjeta
    valor_gorjeta = valor_conta * fator_gorjeta

    return valor_gorjeta

# --- Exemplo de Uso ---
if __name__ == "__main__":
    
    print("--- Calculadora de Gorjeta ---")
    
    # 1. Simulação com valores
    valor_total = 75.50
    porcentagem = 15.0  # 15% de gorjeta
    
    # Chamada da função
    gorjeta = calcular_gorjeta(valor_total, porcentagem)
    
    # Cálculo do total a pagar
    total_a_pagar = valor_total + gorjeta

    # Exibição dos resultados
    print(f"\nValor total da conta: R$ {valor_total:.2f}")
    print(f"Porcentagem de gorjeta desejada: {porcentagem:.1f}%")
    print("-" * 30)
    print(f"Valor da gorjeta: R$ {gorjeta:.2f}")
    print(f"TOTAL a pagar (Conta + Gorjeta): R$ {total_a_pagar:.2f}")
    print("-" * 30)
    
    # 2. Exemplo com entrada do usuário (para testar interativamente)
    try:
        conta = float(input("\nDigite o valor da conta: R$ "))
        perc = float(input("Digite a porcentagem da gorjeta (ex: 10): "))
        
        gorjeta_usuario = calcular_gorjeta(conta, perc)
        total_usuario = conta + gorjeta_usuario
        
        print(f"\nGorjeta a ser paga: R$ {gorjeta_usuario:.2f}")
        print(f"Total final: R$ {total_usuario:.2f}")

    except ValueError:
        print("\nErro: Por favor, insira apenas números para o cálculo.")