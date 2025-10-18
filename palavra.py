import string

def verificar_palindromo(texto: str) -> None:
    """
    Verifica se uma palavra ou frase é um palíndromo, ignorando espaços e pontuação.
    Retorna "Sim" se for palíndromo, e "Não" caso contrário.

    Parâmetros:
    texto (str): A palavra ou frase a ser verificada.
    """
    print(f"Verificando a frase: '{texto}'")
    
    # 1. Normalizar o texto:
    
    # Remover espaços em branco
    texto_limpo = texto.replace(" ", "")
    
    # Remover pontuação e converter para minúsculas
    # O str.maketrans e translate removem todos os caracteres de pontuação
    tabela_traducao = str.maketrans('', '', string.punctuation)
    texto_limpo = texto_limpo.translate(tabela_traducao).lower()
    
    # 2. Inverter a string normalizada
    # [::-1] é uma técnica de fatiamento (slice) em Python que inverte uma string
    texto_invertido = texto_limpo[::-1]
    
    # 3. Comparar
    if texto_limpo == texto_invertido:
        print("Resultado: Sim")
    else:
        print("Resultado: Não")
        
    # print(f"  (Normalizado: '{texto_limpo}')") # Opcional: para debug/visualização
    # print(f"  (Invertido: '{texto_invertido}')") # Opcional: para debug/visualização
    print("-" * 30)


# --- Exemplos de Uso ---
if __name__ == "__main__":
    
    # Palíndromo simples
    verificar_palindromo("radar") 
    
    # Palíndromo com espaços, pontuação e letras maiúsculas/minúsculas
    verificar_palindromo("A mala nada na lama.") 
    
    # Palíndromo com acentuação (Nota: Para lidar com acentos, seria necessário um passo extra de normalização, mas é ignorado aqui por simplicidade)
    verificar_palindromo("Socorram-me, subi no onibus em Marrocos!") 
    
    # Não é palíndromo
    verificar_palindromo("Olá Mundo") 
    
    # Exemplo com entrada do usuário
    entrada_usuario = input("Digite uma palavra ou frase para verificar se é um palíndromo: ")
    verificar_palindromo(entrada_usuario)