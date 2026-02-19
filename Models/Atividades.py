import sqlite3

#conectando o banco de dados
from Connection.conexao import cursor, conexao

#busca no banco de dados quantas estrelas o aluno ja tem
def buscar_estrelas(id_aluno):
    cursor.execute(
        "SELECT estrelas FROM progresso WHERE id_aluno = ?",
        (id_aluno,)
    )
    resultado = cursor.fetchone()
    return resultado[0] if resultado else 0

#Modifica no banco de dados as estrelas do aluno
def adicionar_estrela(id_aluno):
    cursor.execute("""
        UPDATE progresso
        SET estrelas = estrelas + 1
        WHERE id_aluno = ?
    """, (id_aluno,))
    conexao.commit()

#o ID aluno é passado como parametro
def fazerAtividades(id_curso):
    # Busca todas as questões disponíveis
    cursor.execute("""
            SELECT id, enunciado, opcao_a, opcao_b, opcao_c, opcao_d, gabarito, dica 
            FROM atividades
            WHERE id_curso = ?                            
        """)
    questoes = cursor.fetchall()
    
    if not questoes:
        print("\nNão há questões cadastradas no banco.")
        return

    #define as estrelas començando com 0 e as letras das opçoes
    estrelas = 0
    letras_opcoes = ['A', 'B', 'C', 'D']


    print(f"\n--- INICIANDO ATIVIDADES ---")
    # Percorre a lista de atividades vinda do banco e gerencia o fluxo de perguntas
    for q in questoes:
        id_q, enunciado,opcao_a, opcao_b, opcao_c,opcao_d, gabarito, dica = q
        
        #mostraperguntas na tela
        print(f"\nQUESTÃO {id_q}: {enunciado}")
        print(f"A) {opcao_a}")
        print(f"B) {opcao_b}")
        print(f"C) {opcao_c}")
        print(f"D) {opcao_d}")

        #Variavel para a dica do aluno
        usar_dica = input("Quer uma dica? (s/n): ").strip().lower()
        #condição a a partir da escolha do aluno
        if usar_dica == "s":
            if dica:
                print(f"Dica: {dica}")
            else:
                print("Esta questão não possui dica.")
        
        # Variavel para o aluno digitar a resposta
        # strip() remove espaços extras
        # upper() transforma a resposta em maiuculo
        resposta = input("\nQual sua resposta ?: ").strip().upper()
       
        #Transforma a letra da resposta na opçao correspondente
        mapeamento = {
                'A': opcao_a,
                'B': opcao_b,
                'C': opcao_c,
                'D': opcao_d,
            }
        


        # Verifica se a resposta digitada é válida
        if resposta in mapeamento:
            texto_escolhido = mapeamento[resposta]
                
            # Comparando o texto da opção escolhida com o gabarito e adiciona a estrela
            if str(texto_escolhido).strip().lower() == str(gabarito).strip().lower():
                
                #Entre paranteses é o id do aluno
                adicionar_estrela(10)
                total = buscar_estrelas(10)
                print(f"⭐ BOA! Você acertou e ganhou uma estrela! (Total: {buscar_estrelas(10)})")
            else:
                print(f"❌ Errado. A resposta correta era a opção que diz: {gabarito}")
        else:
            print("⚠️ Opção inválida! Digite apenas A, B, C ou D.")

    # Exibi o resultado final para o aluno
    print("\n" + "="*30)
    print(f"FIM DA ATIVIDADE!")
    print(f"Agora voce tem {buscar_estrelas(10)} Estrelas")
    print("="*30)

    
