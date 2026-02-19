import sqlite3
from Models.Atividades import adicionar_estrela, buscar_estrelas, fazerAtividades 
from Models.ListarCursos import listar_cursos_progresso
#Importando a biblioteca das datas
from datetime import date
#conectando o banco de dados
from Connection.conexao import cursor, conexao

def progresso_diario(id_usuario):
    hoje = date.today()
    # O SQL busca o total de linhas (COUNT) e a soma de acertos (SUM)
    # DATE('now') é uma função do SQLite que pega a data de hoje automaticamente
    cursor.execute("""
        SELECT COUNT(*),
               SUM(status)
        FROM usuario_atividade
        WHERE id_usuario = ?
        AND data = ?
    """, (id_usuario, hoje))

    #Essa linha pega o resultado da conta feita pelo banco de dados (como o total de acertos) 
    # e guarda esse valor dentro de variáveis para que o Python possa usá-las.
    acertos, feitas = cursor.fetchone()

    # O uso do 'or 0' serve para evitar que apareça "None" caso o aluno não tenha feito nada hoje
    print("\n📅 PROGRESSO DE HOJE")
    print(f"Atividades feitas: {feitas or 0}")
    print(f"Estrelas Ganhas: {acertos or 0}")

def progresso_por_curso(id_usuario):
    id_curso = listar_cursos_progresso(id_usuario)

    if not id_curso:
        return

    cursor.execute("""
        SELECT COUNT(*),
               SUM(status)
        FROM usuario_atividade
        WHERE id_usuario = ?
        AND id_atividade IN (
            SELECT id_atividades
            FROM atividades
            WHERE id_curso = ?)
    """, (id_usuario, id_curso))

    acerto, status  = cursor.fetchone()

    print("\n📘 PROGRESSO DO CURSO")
    print(f"Atividades feitas: {status or 0}")
    print(f"Estrelas Ganhas: {acerto or 0}")
   

def progresso_total(id_usuario):
    # O SQL vai percorrer a tabela 'usuario_atividade' em busca do id_usuario
    cursor.execute("""
        SELECT COUNT(*),
               SUM(acerto)
        FROM usuario_atividade
        WHERE id_usuario = ? AND acerto = 1
    """, (id_usuario,))
    
    cursor.execute("""
        SELECT COUNT(*),
               SUM(status)
        FROM usuario_atividade
        WHERE id_usuario = ?
    """, (id_usuario,))

    
    #Essa linha pega o resultado da conta feita pelo banco de dados (como o total de acertos) 
    # e guarda esse valor dentro de variáveis para que o Python possa usá-las.
    acertos, feitas = cursor.fetchone()

    
   
    
    # O uso do 'or 0' serve para evitar que apareça "None" caso o aluno não tenha feito nada hoje
    print("\n🌍 PROGRESSO TOTAL")
    print(f"Total de atividades feitas: {feitas or 0}")
    print(f"Total de estrelas ganhas: {acertos or 0}")    
    