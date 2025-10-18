from datetime import date
from datetime import datetime

def calcular_dias_de_vida():
    """
    Solicita a data de nascimento do usuário e calcula quantos dias
    ele viveu até a data atual.
    """
    
    print("--- Calculadora de Dias Vivos ---")

    # 1. Obter a data de nascimento do usuário
    while True:
        data_str = input("Digite sua data de nascimento (formato DD/MM/AAAA, ex: 15/05/1990): ")
        try:
            # Tenta converter a string para um objeto datetime.date
            data_nascimento = datetime.strptime(data_str, "%d/%m/%Y").date()
            
            # Garante que a data de nascimento não é futura
            if data_nascimento > date.today():
                print("A data de nascimento não pode ser uma data futura.")
                continue
            
            break
        except ValueError:
            print("Formato de data inválido. Use o formato DD/MM/AAAA (ex: 15/05/1990).")

    # 2. Obter a data atual do sistema
    data_hoje = date.today()

    # 3. Calcular a diferença de tempo (timedelta)
    diferenca = data_hoje - data_nascimento

    # 4. Obter o total de dias a partir da diferença
    dias_vividos = diferenca.days

    # 5. Exibir o resultado
    print("\n=====================================")
    print("RESULTADO")
    print(f"Data de Nascimento: {data_nascimento.strftime('%d de %B de %Y')}")
    print(f"Data de Hoje:       {data_hoje.strftime('%d de %B de %Y')}")
    print("-" * 37)
    print(f"Você está vivo há um total de: {dias_vividos:,} dias.")
    print("=====================================")

# Executa o programa principal
if __name__ == "__main__":
    calcular_dias_de_vida()