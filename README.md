# Gerenciador de Assinaturas

CLI em Python para controlar assinaturas recorrentes (streaming, domínios, softwares etc.), calcular quanto elas somam por mês e avisar quando uma cobrança está próxima.

## Funcionalidades

- Cadastro de assinaturas mensais ou anuais
- Cálculo do total mensal comprometido (assinaturas anuais entram divididas por 12)
- Alerta de vencimento para cobranças nos próximos 3 dias
- Revisão de assinaturas cadastradas há mais de 6 meses (bom momento pra reavaliar se ainda vale a pena)
- Exportação para CSV
- Exclusão de assinatura por ID

## Tecnologias

Python 3 puro — só biblioteca padrão (`sqlite3`, `csv`, `datetime`, `os`). Sem dependências externas.

## Como rodar

```bash
git clone https://github.com/JMarcelloF/gerenciador-assinaturas.git
cd gerenciador-assinaturas
python main.py
```

O banco SQLite é criado automaticamente na pasta `data/` na primeira execução.

## Estrutura

```
gerenciador-assinaturas/
├── main.py         # menu e fluxo de interação com o usuário
├── db_manager.py   # camada de acesso ao SQLite
└── utils.py        # cálculo de totais, alertas de vencimento, exportação CSV
```

## Notas técnicas

Esse projeto passou por uma revisão antes de subir pro GitHub — encontrei e corrigi três bugs que existiam na versão original:

1. O tipo da assinatura (mensal/anual) estava sendo confundido com a data de término no cadastro, então o cálculo de assinaturas anuais nunca era aplicado corretamente.
2. Cadastrar uma assinatura não-mensal derrubava o programa com erro de banco de dados (constraint `NOT NULL` violada).
3. A função de "revisar assinaturas antigas" comparava a data errada e nunca retornava nenhum resultado.

Os três estão corrigidos e testados nesta versão.
