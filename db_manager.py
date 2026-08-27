# db_manager.py
import sqlite3
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="data/assinaturas.db"):
        # Garantir que o diretório de dados exista
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.create_tables()

    def create_tables(self):
        """Criar as tabelas necessárias se não existirem."""
        # Conectar ao banco de dados
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Criar a tabela de assinaturas, se não existir
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS assinaturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            valor REAL NOT NULL,
            data_cobranca TEXT NOT NULL,
            tipo TEXT NOT NULL,
            data_termino TEXT,
            data_cadastro TEXT NOT NULL,
            ativo INTEGER DEFAULT 1
        )
        ''')
        
        # Salvar as alterações e fechar a conexão
        conn.commit()
        conn.close()

    def adicionar_assinatura(self, nome, valor, data_cobranca, tipo, data_termino=None):
        """Adiciona uma nova assinatura ao banco de dados."""
        # Conectar ao banco de dados
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        data_cadastro = datetime.now().strftime("%Y-%m-%d")
        
        # Inserir a nova assinatura na tabela
        cursor.execute('''
        INSERT INTO assinaturas (nome, valor, data_cobranca, tipo, data_termino, data_cadastro)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', (nome, valor, data_cobranca, tipo, data_termino, data_cadastro))
        
        # Salvar as alterações e fechar a conexão
        conn.commit()
        conn.close()

    def listar_assinaturas(self):
        """Retorna todas as assinaturas ativas."""
        # Conectar ao banco de dados
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Selecionar todas as assinaturas ativas
        cursor.execute('''
        SELECT * FROM assinaturas WHERE ativo = 1
        ORDER BY data_cobranca
        ''')
        
        # Recuperar todas as assinaturas
        assinaturas = cursor.fetchall()
        conn.close()
        return assinaturas

    def get_assinaturas_antigas(self, meses=6):
        """Retorna assinaturas com mais de X meses."""
        # Conectar ao banco de dados
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Obter a data limite para filtragem
        data_limite = datetime.now().strftime("%Y-%m-%d")
        
        # Selecionar assinaturas cadastradas há mais de X meses.
        # Antes comparava com data_cobranca (a PRÓXIMA cobrança, sempre
        # perto de hoje) em vez de data_cadastro (quando foi registrada),
        # então nunca encontrava nada.
        cursor.execute('''
        SELECT * FROM assinaturas 
        WHERE ativo = 1 
        AND data_cadastro <= date(?, '-6 months')
        ''', (data_limite,))
        
        # Recuperar as assinaturas antigas
        assinaturas = cursor.fetchall()
        conn.close()
        return assinaturas

    def excluir_assinatura(self, assinatura_id):
        """Exclui uma assinatura do banco de dados pelo ID."""
        # Conectar ao banco de dados
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Executar a exclusão
        cursor.execute('''
        DELETE FROM assinaturas WHERE id = ?
        ''', (assinatura_id,))
        
        # Salvar as alterações e fechar a conexão
        conn.commit()
        conn.close()