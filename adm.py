import addons as addons
import mariadb
import conexao

def AddAdmin(NomeAdm, Nome, Sobrenome, senha, cpf): #add novo adminstrador, apenas outro adm pode
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        senha = addons.Cripto(senha)

        if addons.VerficaCpf(cpf) is False:
            return "Cpf errado"

        cursor.execute("INSERT INTO Admin (NomeAdm, senha, cpf, nome, sobrenome) VALUES (?, ?, ?, ?, ?)", (NomeAdm, senha, cpf, Nome, Sobrenome))

        conn.commit()
        print(f"Perfil de adminstrador {NomeAdm} de {Nome} criado!")


    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def AtivaGrupo(NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo)
    if id_grupo is None:
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE grupos SET status = ? WHERE GrupoID = ?", ("Ativo", id_grupo))

        conn.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()

def AtivaUsu(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE usuarios SET status = ? WHERE UsuID = ?", ("Ativo", id_usu))

        conn.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()

def BuscaIdAdm(NomeAdm):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT AdmID FROM Admin WHERE NomeAdm = ?", (NomeAdm,))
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
            "SELECT GrupoID from grupos WHERE NomeGrupo = ? AND status = ?",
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

def DeletarGrupo(NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo)
    if id_grupo is None:
        print("Grupo inexistente")
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM grupos WHERE GrupoID = ?", (id_grupo,))

        conn.commit()
        print(f"Grupo {NomeGrupo} deletado!")
        
    except mariadb.Error as e:
        conn.rollback()
        print(f"erro: {e}")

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

def DesativaGrupo(NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo)
    if id_grupo is None:
        return

    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE grupos SET status = ? WHERE GrupoID = ?", ("Inativo", id_grupo))

        conn.commit()

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()

def GrupoDenuncia():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT g.GrupoID, g.NomeGrupo, COUNT(d.GrDenunciado) as quanti " \
        "FROM grupos g " \
        "JOIN denuncia d ON d.GrDenunciado = g.GrupoID " \
        "GROUP BY g.GrupoID, g.NomeGrupo " \
        "HAVING quanti >= 3 " \
        "ORDER BY quanti DESC")

        grupos = cursor.fetchall()
        for grupo in grupos:
            print(f"id {grupo[0]} - {grupo[1]} | Denuncias = {grupo[2]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def ListaGrupos():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT GrupoID, NomeGrupo, status FROM grupos ")

        lista = cursor.fetchall()
        for grupo in lista:
            print(f"id {grupo[0]} - {grupo[1]} | status = {grupo[2]}")

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def ListaUsuarios():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM usuarios")
        coluna = cursor.fetchall()
        for pessoa in coluna:
            print(f"ID:{pessoa[0]} - Nome de perfil: {pessoa[1]} | Nome: {pessoa[2]} {pessoa[3]} | Status = {pessoa[6]}")
            
    except mariadb.Error as e:
        print(f"Erro: {e}")
        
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

def MaisAmigos():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT u.UsuID, u.NomePerfil, COUNT(*) AS amizades " \
        "FROM (" \
        "SELECT amigo1ID FROM amigos WHERE status = ? UNION ALL SELECT amigo2ID FROM amigos WHERE status = ?) a " \
        "JOIN usuarios u on u.UsuID = a.amigo1ID " \
        "GROUP BY u.UsuID " \
        "ORDER BY amizades DESC " \
        "LIMIT 1", ("Amigos", "Amigos"))

        amigo = cursor.fetchone()
        print(f"id {amigo[0]}- {amigo[1]} | Amizades = {amigo[2]}")

    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def MotivosDenunciaGrupos():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT motivo, COUNT(DISTINCT motivo) AS quantidade " \
        "FROM denuncia " \
        "WHERE denunciado IS NULL " \
        "GROUP BY motivo " \
        "ORDER BY quantidade DESC")

        motivos = cursor.fetchall()
        for motivo in motivos:
            print(f"{motivo[0]} | Quantidade = {motivo[1]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def MotivosDenunciaPessoas():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT motivo, COUNT(DISTINCT motivo) AS quantidade " \
        "FROM denuncia " \
        "WHERE GrDenunciado IS NULL " \
        "GROUP BY motivo " \
        "ORDER BY quantidade DESC")

        motivos = cursor.fetchall()
        for motivo in motivos:
            print(f"{motivo[0]} | Quantidade = {motivo[1]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def MsgPessoaTempo(NomePerfil, Inicio, Fim):
    id_usu = BuscaIdUsu(NomePerfil)
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT u.UsuID, u.NomePerfil, COUNT(DISTINCT m.MsgID) as quantidade " \
        "FROM mensagem m " \
        "LEFT JOIN CaixaMensagem cx ON cx.MsgID = m.MsgID AND cx.UsuID = ? " \
        "JOIN usuarios u ON u.UsuID = ? " \
        "WHERE (m.remetente = ? or cx.UsuID = ?) " \
        "AND m.criado < ? " \
        "AND m.criado >= ? ", (id_usu, id_usu, id_usu, id_usu, Fim, Inicio))

        pessoa = cursor.fetchone()
        print(f"id {pessoa[0]} - {pessoa[1]} | Mensagens = {pessoa[2]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def PercentualMsg():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT cx.UsuID, COUNT(DISTINCT cx.MsgID) as quanti, ROUND(100.0 * COUNT(DISTINCT cx.MsgID)/ SUM(COUNT(DISTINCT cx.MsgID)) OVER (), 2) AS percentual " \
        "FROM CaixaMensagem cx " \
        "JOIN mensagem m ON cx.MsgID = m.MsgID " \
        "WHERE m.remetente <> cx.UsuID " \
        "GROUP BY cx.UsuID " \
        "ORDER BY quanti DESC")

        lista = cursor.fetchall()
        for pessoa in lista:
            nome = BuscaNomeUsu(pessoa[0])
            print(f"id {pessoa[0]}- {nome} | Quantidade recebida = {pessoa[1]} | Porcentagem = {pessoa[2]}%\n")

    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def PessoasDenuncia():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT u.UsuID, u.NomePerfil, COUNT(d.denunciado) as quanti " \
        "FROM usuarios u " \
        "JOIN denuncia d ON d.denunciado = u.UsuID " \
        "GROUP BY u.UsuID, u.NomePerfil " \
        "HAVING quanti >= 3 " \
        "ORDER BY quanti DESC")

        pessoas = cursor.fetchall()
        for pessoa in pessoas:
            print(f"id {pessoa[0]} - {pessoa[1]} | Denuncias = {pessoa[2]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def PessoasMaisGrupos():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT ug.UsuID, u.NomePerfil, COUNT(g.GrupoID) as Qgrupos " \
        "FROM grupos g " \
        "JOIN UsuGrupo ug ON g.GrupoID = ug.GrupoID " \
        "JOIN usuarios u ON ug.UsuID = u.UsuID " \
        "GROUP BY UsuID " \
        "ORDER BY Qgrupos DESC")

        pessoas = cursor.fetchall()
        for pessoa in pessoas:
            print(f"id {pessoa[0]} - {pessoa[1]} | Grupos = {pessoa[2]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def PessoaInativaMsg():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT remetente, MAX(criado) AS tempo " \
        "FROM mensagem " \
        "GROUP BY remetente " \
        "ORDER BY tempo ASC " \
        "LIMIT 1")

        pessoa = cursor.fetchone()
        print(f"{pessoa[0]} | Última mensagem = {pessoa[1]}")


    except mariadb.Error as e:
        print(f"erro: {e}")
    
    conn.close()

def QuantiPessoasGrupo():
    conn = conexao.conectionAdm()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT g.NomeGrupo, COUNT(ug.UsuID) AS pessoas " \
        "FROM grupos g " \
        "JOIN UsuGrupo ug ON g.GrupoID = ug.GrupoID " \
        "WHERE g.status = ? "
        "GROUP BY g.NomeGrupo "
        "ORDER BY pessoas DESC", ("Ativo",))

        grupos = cursor.fetchall()
        for grupo in grupos:
            print(f"{grupo[0]} | Quantidade = {grupo[1]}")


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

