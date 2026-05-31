def criar_no():
    # Cria uma lista onde a posição 0 guarda 26 numeros(letras de A a Z) e a posição 1 diz se a palavra acabou
    return [[None] * 26, False]


def char_para_indice(letra):
    # Transforma a letra em um número de 0 a 25 para descobrir sua posição na lista
    # o - A é para manter dentro dos 26 numeros da lista e não ser 97+
    return ord(letra.lower()) - ord('a')


def inserir(raiz, palavra):
    # Começa a leitura a partir do topo (raiz) da árvore
    atual = raiz

    # Passa por cada letra da palavra
    for letra in palavra:
        # Descobre o número da posição da letra atual
        indice = char_para_indice(letra)

        # Se essa posição estiver vazia, cria um novo nó para essa letra
        if atual[0][indice] is None:
            # Coloca a nova estrutura de nó vazia nessa posição
            atual[0][indice] = criar_no()

        # Entra no nó dessa letra para continuar o caminho
        atual = atual[0][indice]

    # Quando o loop das letras termina, marca que uma palavra completa acabou aqui
    atual[1] = True


def buscar_prefixo(raiz, prefixo):
    # Começa a busca a partir do topo (raiz) da árvore
    atual = raiz

    # Passa por cada letra do pedaço de palavra
    for letra in prefixo:
        # Descobre o número da posição da letra atual
        indice = char_para_indice(letra)

        # Se a posição dessa letra estiver vazia, significa que o prefixo não existe
        if atual[0][indice] is None:
            # Para a função e avisa que não encontrou
            return False

        # Entra no nó da letra encontrada para verificar a próxima letra
        atual = atual[0][indice]

    # Se o loop terminou sem dar erro, significa que o prefixo inteiro foi encontrado
    return True



# Cria o ponto inicial da nossa árvore vazia
dicionario = criar_no()

inserir(dicionario, "casa")
inserir(dicionario, "amigo")
inserir(dicionario, "amor")
inserir(dicionario, "caixa")
inserir(dicionario, "caindo")

print("Existe alguma palavra que começa com 'ami'?")
print(buscar_prefixo(dicionario, "ami"))

print("\nExiste alguma palavra que começa com 'cai'?")
print(buscar_prefixo(dicionario, "cai"))

print("\nExiste alguma palavra que começa com 'ru'?")
print(buscar_prefixo(dicionario, "ru"))

'''           [Dicionario Nó Raiz]
                 /            \
            (A = 0)           (C = 2)
              /                  \
         [letra A]              [letra C]
             |                    |
         [letra M]             [letra A]  
             |                /         \
         [letra O]         (S = 18)    (I = 8)
             |            /                 \
         [letra R]   [letra S]        [letra I]
                          |                  |
                       [letra A]        [letra X]
                                             |
                                          [letra A]
'''