import json
import os
import pandas as pd

ARQUIVO_DADOS = "estoque.json"
ARQUIVO_CSV = "estoque_logistica.csv"


def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, 'r') as f:
            return json.load(f)
    return {}

def salvar_dados(estoque):
    with open(ARQUIVO_DADOS, 'w') as f:
        json.dump(estoque, f, indent=4)
    exportar_para_planilha(estoque)

def exportar_para_planilha(estoque):
    if not estoque:
        return

    dados_formatados = []
    for nome, info in estoque.items():
        dados_formatados.append({
            "Produto": nome,
            "Quantidade": info['quantidade'],
            "Preço Unitário": info['preco'],
            "Valor Total": info['quantidade'] * info['preco']
        })

    df = pd.DataFrame(dados_formatados)
    df.to_csv(ARQUIVO_CSV, index=False, sep=';', encoding='latin-1')

def cadastrar_produto(estoque):
    print("\n--- CADASTRO DE PRODUTO ---")
    nome = input("Nome do produto: ").strip().upper()
    try:
        quantidade = int(input(f"Quantidade inicial de {nome}: "))
        preco = float(input(f"Preço unitário: R$ "))
        estoque[nome] = {"quantidade": quantidade, "preco": preco}
        salvar_dados(estoque)
        print(f"✅ {nome} cadastrado e planilha atualizada!")
    except ValueError:
        print("❌ Erro: Use números para quantidade e preço.")

def listar_estoque(estoque):
    print("\n--- INVENTÁRIO ATUAL ---")
    if not estoque:
        print("Estoque vazio.")
        return
    print(f"{'PRODUTO':<20} | {'QTD':<8} | {'PREÇO':<10} | {'TOTAL':<10}")
    print("-" * 55)
    for nome, info in estoque.items():
        total = info['quantidade'] * info['preco']
        print(f"{nome:<20} | {info['quantidade']:<8} | R${info['preco']:>8.2f} | R${total:>8.2f}")

def movimentar_estoque(estoque):
    print("\n--- MOVIMENTAÇÃO (ENTRADA/SAÍDA) ---")
    nome = input("Nome do produto: ").strip().upper()
    if nome in estoque:
        try:
            qtd = int(input(f"Qtd para somar/subtrair (Atual: {estoque[nome]['quantidade']}): "))
            if estoque[nome]['quantidade'] + qtd < 0:
                print("❌ Erro: Saldo não pode ser negativo!")
            else:
                estoque[nome]['quantidade'] += qtd
                salvar_dados(estoque)
                print(f"✅ Estoque atualizado!")
        except ValueError:
            print("❌ Erro: Digite um número inteiro.")
    else:
        print("⚠️ Produto não encontrado.")

def relatorio_alerta(estoque, limite=5):
    print(f"\n--- ALERTA: ESTOQUE BAIXO (Limite {limite}) ---")
    encontrados = False
    for nome, info in estoque.items():
        if info['quantidade'] <= limite:
            print(f"⚠️ {nome:<20} | Restam {info['quantidade']} un!")
            encontrados = True
    if not encontrados:
        print("✅ Estoque em níveis normais.")

def remover_produto(estoque):
    nome = input("\nNome do produto para remover: ").strip().upper()
    if nome in estoque:
        del estoque[nome]
        salvar_dados(estoque)
        print(f"🗑️ {nome} removido do sistema.")
    else:
        print("⚠️ Produto não encontrado.")


def menu():
    estoque = carregar_dados()
    while True:
        print("\n=== STOCKMASTER PRO - LOGÍSTICA ===")
        print("1. Cadastrar Novo Produto")
        print("2. Listar Estoque Completo")
        print("3. Dar Entrada/Saída")
        print("4. Ver Alertas")
        print("5. Remover Produto")
        print("6. Sair")
        
        opcao = input("Opção: ")
        
        if opcao == '1': cadastrar_produto(estoque)
        elif opcao == '2': listar_estoque(estoque)
        elif opcao == '3': movimentar_estoque(estoque)
        elif opcao == '4': relatorio_alerta(estoque)
        elif opcao == '5': remover_produto(estoque)
        elif opcao == '6': break
        else: print("⚠️ Opção inválida.")

if __name__ == "__main__":
    menu()