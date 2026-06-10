#João Victor Rodrigues de Mattos
# RM: 564249

#Enzo Amá Fatobene
# RM: 562136

#Paulo Henrique Barboza de Oliveira Ramos
# RM: 562179

#Leonardo Borges da costa
# RM: 565966

#Pedro Henrique Araujo de Abreu
# RM: 561924

class ItemEspacial:
    def __init__(self, nome, peso):
        self.nome = nome
        self.peso = peso
        self.pilha = None  # Aqui vai guardar o número da pilha onde o material está fisicamente

    def __str__(self):
        return f"{self.nome} ({self.peso}kg) - Localização: Pilha {self.pilha}"


class ArmazemLunar:
    def __init__(self):
        # Catálogo vai estar ordem alfabética para a busca rápida funcionar
        self.catalogo = []

        # Aqui é a lista que gerencia as várias colunas de caixas no pátio
        self.patio_pilhas = []

        # E aqui mostra o histórico de comandos para a função de desfazer
        self.historico = []

    # Busca Binária: Complexidade O(log n)
    # A função vai usar a busca binária para cortar o caminho pela metade e achar um dos itens
    # Como a lista é alfabética, os itens com nomes iguais ficam colados
    # Então, achando um, o código olha os vizinhos para coletar todos os repetidos
    def buscar_por_nome(self, texto_busca):
        if not self.catalogo:
            return []

        inicio = 0
        fim = len(self.catalogo) - 1
        texto_busca = texto_busca.lower()
        encontrados = []

        indice_match = -1
        while inicio <= fim:
            meio = (inicio + fim) // 2
            item_meio = self.catalogo[meio]
            nome_meio = item_meio.nome.lower()

            if nome_meio.startswith(texto_busca):
                indice_match = meio
                break
            elif nome_meio < texto_busca:
                inicio = meio + 1
            else:
                fim = meio - 1

        # Se encontrou o local, varre os vizinhos para pegar duplicatas com pesos diferentes
        if indice_match != -1:
            # Varre para a esquerda
            esq = indice_match
            while esq >= 0 and self.catalogo[esq].nome.lower().startswith(texto_busca):
                encontrados.append(self.catalogo[esq])
                esq -= 1

            encontrados.reverse()  # Ajusta a ordem dos itens da esquerda

            # Varre para a direita
            dir = indice_match + 1
            while dir < len(self.catalogo) and self.catalogo[dir].nome.lower().startswith(texto_busca):
                encontrados.append(self.catalogo[dir])
                dir += 1

        return encontrados

    # Manipulação de Pilhas: Complexidade O(1)
    # Colocar um elemento no topo de uma lista específica acontece em um só passo
    # A organização alfabética do catálogo associado é rápida e mantém a busca otimizada
    def adicionar_material(self, nome, peso):
        novo_item = ItemEspacial(nome, peso)

        self.catalogo.append(novo_item)
        self.catalogo.sort(key=lambda x: x.nome.lower())

        # Aqui procura uma pilha onde o peso do novo item respeite o material de baixo
        for indice, pilha in enumerate(self.patio_pilhas):
            if len(pilha) == 0 or novo_item.peso <= pilha[-1].peso:
                pilha.append(novo_item)
                novo_item.pilha = indice + 1  # Registra visualmente a pilha atualizada
                self.historico.append(("ADICIONAR", novo_item, indice))
                print(f"Pronto, '{novo_item.nome}' foi colocado na pilha {indice + 1}.")
                return

        # Abre uma nova coluna no chão se o item for muito pesado para os topos atuais
        nova_pilha = [novo_item]
        self.patio_pilhas.append(nova_pilha)
        indice_nova = len(self.patio_pilhas) - 1
        novo_item.pilha = indice_nova + 1

        self.historico.append(("ADICIONAR", novo_item, indice_nova))
        print(f"Como é pesado, criamos a pilha {indice_nova + 1} para o material '{novo_item.nome}'.")

    # Pilha (Undo): Complexidade O(1)
    # A função remove o último registro do topo da nossa pilha de histórico instantaneamente
    def desfazer_ultimo(self):
        if not self.historico:
            print("Não tem nenhuma ação recente para desfazer.")
            return

        acao, item, indice_pilha = self.historico.pop()

        if acao == "ADICIONAR":
            self.patio_pilhas[indice_pilha].pop()
            self.catalogo.remove(item)
            print(f"Ação desfeita. O material '{item.nome}' de {item.peso}kg foi removido.")

    # Recursão: Complexidade O(n)
    # O código vai retirando elemento por elemento do topo da pilha e guardando na memória do computador.
    # Quando acha a combinação exata de nome e peso, ele para e começa a devolver o resto na ordem certa.
    def retirar_recursivo(self, pilha, nome_alvo, peso_alvo):
        if not pilha:
            return None

        item_topo = pilha.pop()

        # Valida se tanto o nome quanto o peso batem com o solicitado
        if item_topo.nome.lower() == nome_alvo.lower() and item_topo.peso == peso_alvo:
            return item_topo

        item_encontrado = self.retirar_recursivo(pilha, nome_alvo, peso_alvo)

        # Reconstrói a pilha na volta da chamada recursiva
        pilha.append(item_topo)

        return item_encontrado


if __name__ == "__main__":
    armazem = ArmazemLunar()

    # Adicionando dois materiais com nomes iguais mas pesos diferentes para testar
    armazem.adicionar_material("Bateria Solar", 25.0)  # Vai para a Pilha 1
    armazem.adicionar_material("Bateria Solar", 10.0)  # Aceita na Pilha 1 (pois é mais leve que 25)
    armazem.adicionar_material("Cilindro de Oxigenio", 15.0)  # Vai criar a Pilha 2 (pois 15 esmaga 10)

    while True:
        print("\nMenu do Armazém Lunar")
        print("1. Adicionar novo material")
        print("2. Ver pilhas de materiais")
        print("3. Buscar material pelo nome")
        print("4. Retirar material")
        print("5. Desfazer última adição")
        print("6. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome do material: ").strip()
            try:
                peso = float(input("Peso (kg): "))
                if peso <= 0:
                    print("Ops, o peso precisa ser maior que zero.")
                    continue
                armazem.adicionar_material(nome, peso)
            except ValueError:
                print("Por favor, digite um número válido para o peso.")

        elif opcao == "2":
            print("\nComo estão as pilhas agora (do topo para a base):")
            tem_material = False
            for i, pilha in enumerate(armazem.patio_pilhas):
                if pilha:
                    tem_material = True
                    print(f"\nPilha {i + 1}:")
                    for item in reversed(pilha):
                        print(f" -> {item.nome} ({item.peso}kg)")
            if not tem_material:
                print("O armazém está vazio no momento.")

        elif opcao == "3":
            nome_busca = input("Qual material você quer buscar? ").strip()
            resultados = armazem.buscar_por_nome(nome_busca)
            if resultados:
                print(f"\nResultados encontrados ({len(resultados)}):")
                for item in resultados:
                    print(f" -> {item}")
            else:
                print("\nNão achamos nenhum material com esse nome.")

        elif opcao == "4":
            nome_busca = input("Qual o nome do material para retirar? ").strip()
            try:
                peso_busca = float(input("Qual o peso exato do material que deseja retirar (kg)? "))
                item_retirado = None

                for i, pilha_atual in enumerate(armazem.patio_pilhas):
                    item_retirado = armazem.retirar_recursivo(pilha_atual, nome_busca, peso_busca)
                    if item_retirado:
                        armazem.catalogo.remove(item_retirado)
                        print(f"\nPronto, tiramos '{item_retirado.nome}' de {item_retirado.peso}kg da pilha {i + 1}.")
                        break

                if not item_retirado:
                    print("\nNão conseguimos achar um material com esse nome e peso nas pilhas.")
            except ValueError:
                print("Por favor, digite um valor correto para o peso.")

        elif opcao == "5":
            armazem.desfazer_ultimo()

        elif opcao == "6":
            print("Fechando o sistema...")
            break

        else:
            print("Opção inválida, tenta de novo.")