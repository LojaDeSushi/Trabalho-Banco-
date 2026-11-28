import addons as addons
import mariadb
import conexao

def AddUsuario(NomePerfil, Nome, Sobrenome, Cpf, senha):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        senha = addons.Cripto(senha)

        if addons.VerficaCpf(Cpf) is False:
            return "errado"

        numCpf = int(Cpf)

        cursor.execute(
            "INSERT INTO usuarios (NomePerfil, nome, sobrenome, CPF, senha) VALUES(?, ?, ?, ?, ?)",
            (NomePerfil, Nome, Sobrenome, numCpf, senha))
        
        conn.commit()
        print(f"Perfil {NomePerfil} de {Nome} criado!")
        return NomePerfil

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def BuscaIdAdm(Nome):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT AdmID FROM Admin WHERE nome = ?", (Nome,))
        adm_id = cursor.fetchone()

        if adm_id is None:
            return None
        return adm_id[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaIdUsu(NomePerfil):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT UsuID FROM usuarios WHERE NomePerfil = ?", (NomePerfil,))
        usu_id = cursor.fetchone()

        if usu_id is None:
            return None
        return usu_id[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaNomeUsu(id_usu):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT NomePerfil FROM usuarios WHERE UsuID = ?", (id_usu,))
        usu_nome = cursor.fetchone()

        return usu_nome[0]
    
    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaIdGrupo(NomeGrupo, NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        print("pessoa não existe")
        return None

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT g.GrupoID from grupos as g join UsuGrupo as u WHERE g.GrupoID = u.GrupoID AND u.UsuID = ? AND g.NomeGrupo = ? AND g.status = ?",
            (id_usu, NomeGrupo, "Ativo"))
        id_grupo = cursor.fetchone()

        return id_grupo[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaNomeGrupo(GrupoID, NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        print("pessoa não existe")
        return None

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT g.NomeGrupo FROM grupos AS g JOIN UsuGrupo AS u WHERE g.GrupoID = u.GrupoID AND u.UsuID = ? AND g.GrupoID = ? AND g.status = ?",
            (id_usu, GrupoID, "Ativo"))
        NomeGrupo = cursor.fetchone()

        return NomeGrupo[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def DesativaUsu(NomePerfil): #adm ou proprio usu
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE usuarios SET status = ? WHERE UsuID = ?", ("Inativo", id_usu))

        conn.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()


def DesativaGrupo(NomeGrupo, NomePerfil): #adm ou criador 
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    id_usu = BuscaIdUsu(NomePerfil)
    if id_grupo is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT UsuID from UsuGrupo WHERE GrupoID = ? and Tipo = ? and UsuID = ?", 
            (id_grupo, "Criador", id_usu))
                
        id_usuAdm = cursor.fetchone()
        if id_usuAdm is None:
            return
        
        cursor.execute("UPDATE grupos SET status = ? WHERE GrupoID = ?", ("Inativo", id_grupo))

        cursor.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()
