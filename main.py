# main.py
from db_manager import DatabaseManager
from utils import *
import os
from datetime import datetime

def main():
    # Inicializa o gerenciador de banco de dados
    db = DatabaseManager()
    
    while True:
        print("\n=== Gerenciador de Assinaturas ===")
        print("1. Cadastrar assinatura")
        print("2. Listar assinaturas")
        print("3. Ver resumo financeiro")
        print("4. Revisar assinaturas antigas")
        print("5. Exportar para CSV")
        print("6. Sair")
        print("7. Excluir assinatura")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            # Solicitar informações da assinatura
            nome = input("Nome do serviço: ")
            while True:
                try:
                    valor = float(input("Valor: "))
                    break
                except ValueError:
                    print("Por favor, insira um valor numérico válido.")
            
            # Confirmar se o valor é descontado todo mês ou uma vez por ano.
            # Isso define o "tipo", usado depois em calcular_total_mensal()
            # para dividir assinaturas anuais por 12.
            desconto_mensal = input("O valor é descontado todo mês? (SIM/NÃO, NÃO = anual): ").strip().lower()
            if desconto_mensal in ["sim", "s"]:
                tipo = "mensal"
                dia_desconto = input("Qual o dia (DD) do mês em que o valor é descontado? ")
                while not dia_desconto.isdigit() or not (1 <= int(dia_desconto) <= 31):
                    dia_desconto = input("Dia inválido. Por favor, insira um dia válido (DD): ")
                data_cobranca = f"{datetime.now().year}-{datetime.now().month:02d}-{int(dia_desconto):02d}"
            else:
                tipo = "anual"
                mes_cobranca = input("Em qual mês (MM) do ano a cobrança é feita? ")
                while not mes_cobranca.isdigit() or not (1 <= int(mes_cobranca) <= 12):
                    mes_cobranca = input("Mês inválido. Digite um valor entre 1 e 12: ")
                dia_cobranca = input("Em qual dia (DD) desse mês? ")
                while not dia_cobranca.isdigit() or not (1 <= int(dia_cobranca) <= 31):
                    dia_cobranca = input("Dia inválido. Por favor, insira um dia válido (DD): ")
                data_cobranca = f"{datetime.now().year}-{int(mes_cobranca):02d}-{int(dia_cobranca):02d}"

            # Término opcional da cobrança (ex: promoção com fim marcado)
            termino_cobranca = input("Deseja adicionar um término para a cobrança? (AAAA-MM-DD ou pressione Enter para não): ").strip()
            while termino_cobranca and not validar_data(termino_cobranca):
                termino_cobranca = input("Data inválida. Use o formato AAAA-MM-DD (ou pressione Enter para não adicionar): ").strip()
            termino_cobranca = termino_cobranca if termino_cobranca else None

            # Adicionar assinatura ao banco de dados
            db.adicionar_assinatura(nome, valor, data_cobranca, tipo, termino_cobranca)
            print("Assinatura cadastrada com sucesso!")
        
        elif opcao == "2":
            # Listar assinaturas ativas
            assinaturas = db.listar_assinaturas()
            print("\nAssinaturas Ativas:")
            print("ID  Serviço           Valor    Próxima Cobrança  Tipo")
            print("-" * 50)
            for ass in assinaturas:
                # Imprimir informações da assinatura
                print(f"{ass[0]:<4}{ass[1]:<18}R${ass[2]:<8.2f}{ass[3]}     {ass[4]}")
            
            # Verificar alertas de vencimento
            alertas = verificar_vencimentos(assinaturas)
            if alertas:
                print("\nALERTAS DE VENCIMENTO:")
                for nome, dias, valor in alertas:
                    print(f"ALERTA: A assinatura do {nome} vence em {dias} dias! Valor: R$ {valor:.2f}")
        
        elif opcao == "3":
            # Calcular total de despesas fixas mensais
            assinaturas = db.listar_assinaturas()
            total = calcular_total_mensal(assinaturas)
            print(f"\nTotal de despesas fixas mensais: R$ {total:.2f}")
        
        elif opcao == "4":
            # Listar assinaturas antigas
            antigas = db.get_assinaturas_antigas()
            if antigas:
                print("\nAssinaturas há mais de 6 meses:")
                for ass in antigas:
                    print(f"- {ass[1]} (R$ {ass[2]:.2f}) - Próxima cobrança: {ass[3]}")
            else:
                print("\nNão há assinaturas antigas para revisar.")
        
        elif opcao == "5":
            # Exportar dados para CSV
            assinaturas = db.listar_assinaturas()
            exportar_csv(assinaturas)
            print("\nDados exportados com sucesso para 'export/resumo_assinaturas.csv'")
        
        elif opcao == "6":
            # Sair do programa
            print("\nObrigado por usar o Gerenciador de Assinaturas!")
            break
        
        elif opcao == "7":
            # Excluir uma assinatura
            assinatura_id = input("Digite o ID da assinatura que deseja excluir: ")
            # Validar se o ID é um número
            if assinatura_id.isdigit():
                db.excluir_assinatura(int(assinatura_id))
                print("Assinatura excluída com sucesso!")
            else:
                print("ID inválido. Por favor, insira um número válido.")

        else:
            print("\nOpção inválida. Por favor, escolha uma opção válida.")

if __name__ == "__main__":
    main()
