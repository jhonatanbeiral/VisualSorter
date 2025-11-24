import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
import time

# ============================================================================
# FUNÇÕES AUXILIARES
# ============================================================================

def gerar_lista(tamanho=50, min_val=10, max_val=100):
    """Gera uma lista de números aleatórios"""
    return [random.randint(min_val, max_val) for _ in range(tamanho)]


def criar_figura_base(titulo):
    """Cria a figura e eixos base para animação"""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_title(titulo, fontsize=16, fontweight='bold')
    ax.set_xlabel("Índice", fontsize=12)
    ax.set_ylabel("Valor", fontsize=12)
    return fig, ax


# ============================================================================
# BUBBLE SORT
# ============================================================================

def bubble_sort_visualizado(tamanho=50, velocidade=20):
    """Visualiza o algoritmo Bubble Sort"""
    lista = gerar_lista(tamanho)
    n = len(lista)
    
    fig, ax = criar_figura_base("Bubble Sort - Algoritmo de Bolha")
    bar_rects = ax.bar(range(len(lista)), lista, color='skyblue', edgecolor='black', linewidth=0.5)
    
    comparacoes = [0]
    trocas = [0]
    
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=10,
                   verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    

    i = [0]
    j = [0]
    
    def atualizar(frame):
        if i[0] >= n:
            text.set_text(f"✅ COMPLETO!\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            for rect in bar_rects:
                rect.set_color('green')
            return bar_rects
        
        if j[0] < n - i[0] - 1:
            comparacoes[0] += 1
            
        
            if lista[j[0]] > lista[j[0] + 1]:
                lista[j[0]], lista[j[0] + 1] = lista[j[0] + 1], lista[j[0]]
                trocas[0] += 1
                cor_troca = 'red'
            else:
                cor_troca = 'orange'
            
            
            for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                rect.set_height(val)
                
                if idx == j[0] or idx == j[0] + 1:
                    rect.set_color(cor_troca)
                elif idx >= n - i[0]:
                    rect.set_color('green')
                else:
                    rect.set_color('skyblue')
            
            text.set_text(f"Comparando: [{j[0]}] vs [{j[0]+1}]\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            j[0] += 1
        else:
            j[0] = 0
            i[0] += 1
        
        return bar_rects
    
    ani = animation.FuncAnimation(fig, atualizar, frames=range(n*n), 
                                   interval=velocidade, repeat=False, blit=False)
    plt.tight_layout()
    plt.show()


# ============================================================================
# SELECTION SORT
# ============================================================================

def selection_sort_visualizado(tamanho=50, velocidade=50):
    """Visualiza o algoritmo Selection Sort"""
    lista = gerar_lista(tamanho)
    n = len(lista)
    
    fig, ax = criar_figura_base("Selection Sort - Seleção Direta")
    bar_rects = ax.bar(range(len(lista)), lista, color='skyblue', edgecolor='black', linewidth=0.5)
    
    comparacoes = [0]
    trocas = [0]
    
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=10,
                   verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    i = [0]
    j = [0]
    min_idx = [0]
    fase = ['buscar']  '
    
    def atualizar(frame):
        if i[0] >= n - 1:
            text.set_text(f"✅ COMPLETO!\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            for rect in bar_rects:
                rect.set_color('green')
            return bar_rects
        
        if fase[0] == 'buscar':
            if j[0] < n:
                comparacoes[0] += 1
                
                if lista[j[0]] < lista[min_idx[0]]:
                    min_idx[0] = j[0]
                
                for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                    rect.set_height(val)
                    if idx == min_idx[0]:
                        rect.set_color('gold')
                    elif idx == j[0]:
                        rect.set_color('orange')
                    elif idx < i[0]:
                        rect.set_color('green')
                    else:
                        rect.set_color('skyblue')
                
                text.set_text(f"Buscando mínimo a partir de [{i[0]}]\nPosição atual: [{j[0]}]\nMínimo encontrado: [{min_idx[0]}]\nComparações: {comparacoes[0]}")
                j[0] += 1
            else:
                fase[0] = 'trocar'
        
        elif fase[0] == 'trocar':
            if min_idx[0] != i[0]:
                lista[i[0]], lista[min_idx[0]] = lista[min_idx[0]], lista[i[0]]
                trocas[0] += 1
            
            for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                rect.set_height(val)
                if idx <= i[0]:
                    rect.set_color('green')
                else:
                    rect.set_color('skyblue')
            
            text.set_text(f"Trocado [{i[0]}] ↔ [{min_idx[0]}]\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            
            i[0] += 1
            j[0] = i[0]
            min_idx[0] = i[0]
            fase[0] = 'buscar'
        
        return bar_rects
    
    ani = animation.FuncAnimation(fig, atualizar, frames=range(n*n*2), 
                                   interval=velocidade, repeat=False, blit=False)
    plt.tight_layout()
    plt.show()


# ============================================================================
# INSERTION SORT
# ============================================================================

def insertion_sort_visualizado(tamanho=50, velocidade=30):
    """Visualiza o algoritmo Insertion Sort"""
    lista = gerar_lista(tamanho)
    n = len(lista)
    
    fig, ax = criar_figura_base("Insertion Sort - Inserção Direta")
    bar_rects = ax.bar(range(len(lista)), lista, color='skyblue', edgecolor='black', linewidth=0.5)
    
    comparacoes = [0]
    trocas = [0]
    
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=10,
                   verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    i = [1]
    j = [0]
    key = [0]
    fase = ['selecionar']
    
    def atualizar(frame):
        if i[0] >= n:
            text.set_text(f"✅ COMPLETO!\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            for rect in bar_rects:
                rect.set_color('green')
            return bar_rects
        
        if fase[0] == 'selecionar':
            key[0] = lista[i[0]]
            j[0] = i[0] - 1
            fase[0] = 'inserir'
        
        elif fase[0] == 'inserir':
            if j[0] >= 0 and lista[j[0]] > key[0]:
                comparacoes[0] += 1
                lista[j[0] + 1] = lista[j[0]]
                trocas[0] += 1
                
                for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                    rect.set_height(val)
                    if idx == j[0] or idx == j[0] + 1:
                        rect.set_color('red')
                    elif idx == i[0]:
                        rect.set_color('orange')
                    elif idx < i[0]:
                        rect.set_color('lightgreen')
                    else:
                        rect.set_color('skyblue')
                
                text.set_text(f"Inserindo {key[0]} na posição correta\nMovendo elemento em [{j[0]}]\nComparações: {comparacoes[0]}")
                j[0] -= 1
            else:
                lista[j[0] + 1] = key[0]
                
                for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                    rect.set_height(val)
                    if idx <= i[0]:
                        rect.set_color('green')
                    else:
                        rect.set_color('skyblue')
                
                i[0] += 1
                fase[0] = 'selecionar'
        
        return bar_rects
    
    ani = animation.FuncAnimation(fig, atualizar, frames=range(n*n), 
                                   interval=velocidade, repeat=False, blit=False)
    plt.tight_layout()
    plt.show()


# ============================================================================
# QUICK SORT
# ============================================================================

def quick_sort_visualizado(tamanho=50, velocidade=50):
    """Visualiza o algoritmo Quick Sort"""
    lista = gerar_lista(tamanho)
    n = len(lista)
    
    fig, ax = criar_figura_base("Quick Sort - Ordenação Rápida")
    bar_rects = ax.bar(range(len(lista)), lista, color='skyblue', edgecolor='black', linewidth=0.5)
    
    comparacoes = [0]
    trocas = [0]
    
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=10,
                   verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    pilha = [(0, n - 1)]
    low = [0]
    high = [0]
    pivot = [0]
    i = [0]
    j = [0]
    fase = ['inicio']
    
    def atualizar(frame):
        if not pilha and fase[0] == 'completo':
            text.set_text(f"✅ COMPLETO!\nComparações: {comparacoes[0]}\nTrocas: {trocas[0]}")
            for rect in bar_rects:
                rect.set_color('green')
            return bar_rects
        
        if fase[0] == 'inicio':
            if pilha:
                low[0], high[0] = pilha.pop()
                if low[0] < high[0]:
                    pivot[0] = lista[high[0]]
                    i[0] = low[0] - 1
                    j[0] = low[0]
                    fase[0] = 'particionar'
                else:
                    fase[0] = 'inicio'
            else:
                fase[0] = 'completo'
        
        elif fase[0] == 'particionar':
            if j[0] < high[0]:
                comparacoes[0] += 1
                
                if lista[j[0]] <= pivot[0]:
                    i[0] += 1
                    lista[i[0]], lista[j[0]] = lista[j[0]], lista[i[0]]
                    trocas[0] += 1
                
                for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                    rect.set_height(val)
                    if idx == high[0]:
                        rect.set_color('purple')
                    elif idx == j[0]:
                        rect.set_color('orange')
                    elif low[0] <= idx <= high[0]:
                        rect.set_color('lightblue')
                    else:
                        rect.set_color('skyblue')
                
                text.set_text(f"Particionando [{low[0]}:{high[0]}]\nPivô: {pivot[0]} (posição {high[0]})\nComparações: {comparacoes[0]}")
                j[0] += 1
            else:
                lista[i[0] + 1], lista[high[0]] = lista[high[0]], lista[i[0] + 1]
                trocas[0] += 1
                pivot_pos = i[0] + 1
                
                pilha.append((pivot_pos + 1, high[0]))
                pilha.append((low[0], pivot_pos - 1))
                
                fase[0] = 'inicio'
        
        return bar_rects
    
    ani = animation.FuncAnimation(fig, atualizar, frames=range(n*n), 
                                   interval=velocidade, repeat=False, blit=False)
    plt.tight_layout()
    plt.show()


# ============================================================================
# MERGE SORT
# ============================================================================

def merge_sort_visualizado(tamanho=50, velocidade=100):
    """Visualiza o algoritmo Merge Sort"""
    lista = gerar_lista(tamanho)
    n = len(lista)
    
    fig, ax = criar_figura_base("Merge Sort - Ordenação por Intercalação")
    bar_rects = ax.bar(range(len(lista)), lista, color='skyblue', edgecolor='black', linewidth=0.5)
    
    comparacoes = [0]
    trocas = [0]
    
    text = ax.text(0.02, 0.95, "", transform=ax.transAxes, fontsize=10,
                   verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    

    tamanho_atual = [1]
    inicio_esq = [0]
    
    def atualizar(frame):
        if tamanho_atual[0] >= n:
            text.set_text(f"✅ COMPLETO!\nComparações: {comparacoes[0]}\nMerges: {trocas[0]}")
            for rect in bar_rects:
                rect.set_color('green')
            return bar_rects
        
        if inicio_esq[0] < n - 1:
            fim_esq = min(inicio_esq[0] + tamanho_atual[0] - 1, n - 1)
            inicio_dir = fim_esq + 1
            fim_dir = min(inicio_esq[0] + tamanho_atual[0] * 2 - 1, n - 1)
            
            if inicio_dir < n:
                                esq = lista[inicio_esq[0]:fim_esq + 1]
                dir = lista[inicio_dir:fim_dir + 1]
                
                i, j, k = 0, 0, inicio_esq[0]
                
                while i < len(esq) and j < len(dir):
                    comparacoes[0] += 1
                    if esq[i] <= dir[j]:
                        lista[k] = esq[i]
                        i += 1
                    else:
                        lista[k] = dir[j]
                        j += 1
                    k += 1
                
                while i < len(esq):
                    lista[k] = esq[i]
                    i += 1
                    k += 1
                
                while j < len(dir):
                    lista[k] = dir[j]
                    j += 1
                    k += 1
                
                trocas[0] += 1
                
                for idx, (rect, val) in enumerate(zip(bar_rects, lista)):
                    rect.set_height(val)
                    if inicio_esq[0] <= idx <= fim_dir:
                        rect.set_color('orange')
                    else:
                        rect.set_color('skyblue')
                
                text.set_text(f"Mesclando [{inicio_esq[0]}:{fim_dir}]\nTamanho: {tamanho_atual[0]}\nComparações: {comparacoes[0]}")
            
            inicio_esq[0] += tamanho_atual[0] * 2
        else:
            tamanho_atual[0] *= 2
            inicio_esq[0] = 0
        
        return bar_rects
    
    ani = animation.FuncAnimation(fig, atualizar, frames=range(n*n), 
                                   interval=velocidade, repeat=False, blit=False)
    plt.tight_layout()
    plt.show()


# ============================================================================
# MENU PRINCIPAL
# ============================================================================

def exibir_menu():
    """Exibe o menu principal"""
    print("\n" + "="*60)
    print(" 🎨 VISUALIZADOR DE ALGORITMOS DE ORDENAÇÃO 🎨")
    print("="*60)
    print("\n📊 Escolha um algoritmo para visualizar:\n")
    print("  1️⃣  - Bubble Sort (Bolha)")
    print("  2️⃣  - Selection Sort (Seleção)")
    print("  3️⃣  - Insertion Sort (Inserção)")
    print("  4️⃣  - Quick Sort (Rápido)")
    print("  5️⃣  - Merge Sort (Intercalação)")
    print("  6️⃣  - Comparar Todos (Sequencial)")
    print("  0️⃣  - Sair")
    print("\n" + "="*60)


def configurar_parametros():
    """Permite ao usuário configurar tamanho e velocidade"""
    print("\n⚙️  CONFIGURAÇÕES")
    print("-" * 40)
    
    try:
        tamanho = int(input("Tamanho da lista (10-100) [padrão: 50]: ") or "50")
        tamanho = max(10, min(100, tamanho))
    except:
        tamanho = 50
    
    try:
        velocidade = int(input("Velocidade em ms (10-200) [padrão: 50]: ") or "50")
        velocidade = max(10, min(200, velocidade))
    except:
        velocidade = 50
    
    print(f"\n✅ Configurado: {tamanho} elementos, {velocidade}ms de intervalo")
    return tamanho, velocidade


def comparar_todos():
    """Executa todos os algoritmos sequencialmente"""
    print("\n🔄 Executando todos os algoritmos sequencialmente...")
    tamanho, velocidade = 30, 20  
    
    print("1/5 - Bubble Sort...")
    bubble_sort_visualizado(tamanho, velocidade)
    
    print("2/5 - Selection Sort...")
    selection_sort_visualizado(tamanho, velocidade)
    
    print("3/5 - Insertion Sort...")
    insertion_sort_visualizado(tamanho, velocidade)
    
    print("4/5 - Quick Sort...")
    quick_sort_visualizado(tamanho, velocidade)
    
    print("5/5 - Merge Sort...")
    merge_sort_visualizado(tamanho, velocidade)
    
    print("\n✅ Comparação completa!")


def main():
    """Função principal do programa"""
    print("\n🚀 Bem-vindo ao Visualizador de Algoritmos de Ordenação!")
    
    while True:
        exibir_menu()
        escolha = input("\n👉 Digite sua escolha: ").strip()
        
        if escolha == '0':
            print("\n👋 Até logo! Obrigado por usar o visualizador!\n")
            break
        
        elif escolha == '6':
            comparar_todos()
        
        elif escolha in ['1', '2', '3', '4', '5']:
            tamanho, velocidade = configurar_parametros()
            
            print(f"\n🎬 Iniciando visualização...")
            
            if escolha == '1':
                bubble_sort_visualizado(tamanho, velocidade)
            elif escolha == '2':
                selection_sort_visualizado(tamanho, velocidade)
            elif escolha == '3':
                insertion_sort_visualizado(tamanho, velocidade)
            elif escolha == '4':
                quick_sort_visualizado(tamanho, velocidade)
            elif escolha == '5':
                merge_sort_visualizado(tamanho, velocidade)
            
            print("✅ Visualização concluída!")
        
        else:
            print("\n❌ Opção inválida! Tente novamente.")
        
        input("\n⏸️  Pressione ENTER para continuar...")


# ============================================================================
# EXECUTAR PROGRAMA
# ============================================================================

if __name__ == "__main__":
    main()