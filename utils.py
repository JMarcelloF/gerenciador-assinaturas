# utils.py
import csv
from datetime import datetime, timedelta
import os


def validar_data(data_str: str) -> bool:
    """Valida se a data está no formato correto (YYYY-MM-DD)."""
    try:
        datetime.strptime(data_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def calcular_total_mensal(assinaturas: list[tuple]) -> float:
    """Calcula o total mensal de todas as assinaturas ativas."""
    total = 0
    for assinatura in assinaturas:
        valor = assinatura[2]  # índice 2 contém o valor
        tipo = assinatura[4]   # índice 4 contém o tipo
        if tipo.lower() == 'anual':
            total += valor / 12
        else:
            total += valor
    return total


def verificar_vencimentos(assinaturas: list[tuple]) -> list[tuple[str, int, float]]:
    """Verifica assinaturas próximas do vencimento (3 dias ou menos)."""
    alertas = []
    hoje = datetime.now().date()

    for assinatura in assinaturas:
        # Verifica se a data de cobrança é válida
        if assinatura[3]:  # Verifica se a data de cobrança não é None
            try:
                data_cobranca = datetime.strptime(assinatura[3], "%Y-%m-%d").date()
                dias_restantes = (data_cobranca - hoje).days

                if 0 <= dias_restantes <= 3:
                    alertas.append((assinatura[1], dias_restantes, assinatura[2]))
            except ValueError:
                print(f"Data de cobrança inválida para a assinatura: {assinatura[1]}")
        else:
            print(f"Data de cobrança não fornecida para a assinatura: {assinatura[1]}")

    return alertas


def exportar_csv(assinaturas: list[tuple], caminho: str = "export/resumo_assinaturas.csv") -> None:
    """Exporta as assinaturas ativas para um arquivo CSV."""
    os.makedirs(os.path.dirname(caminho), exist_ok=True)

    with open(caminho, 'w', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(['Nome', 'Valor', 'Data de Cobrança', 'Tipo'])

        for assinatura in assinaturas:
            writer.writerow([assinatura[1], assinatura[2],
                           assinatura[3], assinatura[4]])
