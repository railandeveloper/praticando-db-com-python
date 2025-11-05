import sqlite3

def conectar():
    conexao = sqlite3.connect('escola.db')
    return conexao


def criar_tabela_estudantes():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
          CREATE TABLE IF NOT EXISTS estudantes(
              id_estudante INTEGER PRIMARY KEY,
              nome TEXT,
              idade INTEGER
          )
        """
    )
    conexao.commit()
    conexao.close()


def criar_tabela_matricula():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
          CREATE TABLE IF NOT EXISTS matricula(
              id_matricula INTEGER PRIMARY KEY,
              nome_disciplina TEXT,
              id INTEGER,
              FOREIGN KEY (id) REFERENCES estudantes(id_estudante)
          )
        """
    )
    conexao.commit()
    conexao.close()


def criar_estudante(nome, idade):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
           INSERT INTO estudantes (nome, idade)
           VALUES (?, ?)
        """,
        (nome, idade)
    )

    conexao.commit()
    conexao.close()


def listar_estudantes():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
    """
       SELECT * FROM estudantes
    """
    )   

    estudantes = cursor.fetchall()
    for estudante in estudantes:
        print(estudante)

    conexao.commit()  
    conexao.close()


def criar_matricula(id_estudante, nome_disciplina):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
           INSERT INTO matricula (id, nome_disciplina)
           VALUES (?, ?)
        """,
        (id_estudante, nome_disciplina)
    )
    conexao.commit()
    conexao.close()


def listar_matriculas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
    """
       SELECT matricula.id_matricula, estudantes.nome, matricula.nome_disciplina 
       FROM matricula
       JOIN estudantes ON matricula.id = estudantes.id_estudante
    """
    )   

    matriculas = cursor.fetchall()
    for matricula in matriculas:
        print(matricula)

        conexao.commit()
        
    conexao.close()

criar_matricula(2, 'direito penal')
listar_matriculas()


