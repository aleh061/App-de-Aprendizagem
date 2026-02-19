import sqlite3
from datetime import date
# Conectando o banco de dados
from Connection.conexao import cursor,conexao

def registrar_resposta(id_usuario, id_atividade):
    hoje = date.today()

    cursor.execute("""
        INSERT INTO usuario_atividade (id_usuario, id_atividade, data, acerto, status)
        VALUES (?, ?, ?, ?, ?)
    """, (id_usuario, id_atividade, hoje, 0, 1))

    conexao.commit()

def acessar_atividades2(id_curso):
    # Busca as atividades da tabela 'atividades' usando o ID do curso selecionado
    cursor.execute("""
        SELECT id_atividades, enunciado, A, B, C, D, gabarito, dica, feito
        FROM atividades 
        WHERE id_curso = ? 
    """, (id_curso,))
    #pega a busca e tranforma em uma varivel
    questoes = cursor.fetchall()

    if questoes:
        # Se houver questões, chama a função para o aluno responder
        fazerAtividades2(questoes) 
    else:
        print("Não ha atividades nesse curso!!")

def fazerAtividades2(questoes):
    print(f"\n--- INICIANDO ATIVIDADES ---")
    
    #Percorre o banco de dados e transforma ele nas opções  
    for q in questoes:
        id_atividade, enunciado, A, B, C, D, gabarito, dica, id_curso = q
        
        print(f"\nQUESTÃO {id_atividade}: {enunciado}")
        print(f"A) {A}")
        print(f"B) {B}")
        print(f"C) {C}")
        print(f"D) {D}")

        #variavel para pedir dica
        usar_dica = input("Quer uma dica? (s/n): ").strip().lower()

        #condicional para o que foi escolhido pelo aluno
        if usar_dica == "s":
            print(f"Dica: {dica}") if dica else print("Esta questão não possui dica.")
        
        #Variavel para guardar resposta do aluno
        resposta = input("Qual sua resposta? (A/B/C/D): ").strip().upper()

        # Valida se o aluno digitou uma das letras permitidas
        if resposta in ['A', 'B', 'C', 'D']:
            registrar_resposta(1, id_atividade)
            # Comparação Direta: Letra digitada e Letra do Gabarito no banco
            if resposta == gabarito.strip().upper():
                
                print(f"⭐ BOA! Você acertou")
            else:
                #Aqui ele define que a letra digita e igual as letras do gabarito
                mapeamento = {'A': A, 'B': B, 'C': C, 'D': D}
                
                print(f"❌ Errado. A resposta correta era a letra {gabarito} ({mapeamento[gabarito]})")
        else:
            print("⚠️ Opção inválida! Digite apenas A, B, C ou D.")

    # Exibi o resultado final para o aluno
    print("\n" + "="*30)
    print(f"FIM DA ATIVIDADE!")
    print("="*30)
