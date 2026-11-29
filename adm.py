import addons as addons
import mariadb
import conexao

def AddAdmin(Nome, senha, cpf):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        senha = addons.Cripto(senha)

        if addons.VerficaCpf(cpf) is False:
            return "Cpf errado"

        cursor.execute("INSERT INTO Admin (nome, senha, cpf) VALUES (?, ?)", (Nome, senha, cpf))

        conn.commit()
        print(f"Perfil de adminstrador {Nome} criado!")


    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def BuscaIdAdm(Nome):
    conn = conexao.conectionAdm()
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
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT UsuID FROM usuarios WHERE NomePerfil = ? AND status = ?", (NomePerfil, "Ativo"))
        usu_id = cursor.fetchone()

        if usu_id is None:
            return None
        return usu_id[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaNomeUsu(id_usu):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT NomePerfil FROM usuarios WHERE UsuID = ?", (id_usu,))
        usu_nome = cursor.fetchone()

        return usu_nome[0]
    
    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaIdGrupo(NomeGrupo):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT GrupoID from grupos WHERE NomeGrupo = ? AND g.status = ?",
            (NomeGrupo, "Ativo"))
        id_grupo = cursor.fetchone()

        return id_grupo[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def BuscaNomeGrupo(GrupoID):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT NomeGrupo FROM grupos WHERE GrupoID = ? AND status = ?",
            (GrupoID, "Ativo"))
        NomeGrupo = cursor.fetchone()

        return NomeGrupo[0]

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def DesativaUsu(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE usuarios SET status = ? WHERE UsuID = ?", ("Inativo", id_usu))

        conn.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()

def DesativaGrupo(NomeGrupo, NomePerfil):
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    id_usu = BuscaIdUsu(NomePerfil)
    if id_grupo is None:
        return

    conn = conexao.conectionAdm()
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

def MembrosGrupos(NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo)

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT UsuID FROM UsuGrupo WHERE GrupoID = ?", (id_grupo,))

        pessoas = cursor.fetchall()
        for pessoa in pessoas:
            nome = BuscaNomeUsu(pessoa[0])
            print(f"{nome}")

    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def RemoveUsuGrupo(NomeGrupo, NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    if id_grupo is None:
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM UsuGrupo WHERE GrupoID = ? and UsuID = ?", (id_grupo, id_usu))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()
