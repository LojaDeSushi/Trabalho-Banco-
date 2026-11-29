import addons as addons
import mariadb
import conexao

def loginUsu(NomePerfil, senha):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        id_usu = BuscaIdUsu(NomePerfil)
        if id_usu is None:
            print("Perfil não existe")
            return None

        cursor.execute("SELECT senha, nome FROM usuarios WHERE UsuID = ?", (id_usu,))
        verdadeira = cursor.fetchone()
        verifica = addons.DesCripto(senha, verdadeira[0])
        if verifica is False:
            print("Senha errada")
            return

        else:
            print(f"Bem vindo {verdadeira[1]}")
            return NomePerfil

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def loginAdm(Nome, senha):
    conn = conexao.conection()
    cursor = conn.cursor()

    try:
        id_adm = BuscaIdAdm(Nome)
        if id_adm is None:
            print("Adm inexistente")
            return None

        cursor.execute("SELECT senha, nome FROM Admin WHERE AdmID = ?", (id_adm,))
        verdadeira = cursor.fetchone()
        verifica = addons.DesCripto(senha, verdadeira[0])
        if verifica is False:
            print("Senha errada")
            return

        else:
            print(f"Bem vindo {verdadeira[1]}")
            return Nome

    except mariadb.Error as e:
        print(f"Erro: {e}")
        
    conn.close()
        
def AddUsuario(NomePerfil, Nome, Sobrenome, Cpf, senha):
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        senha = addons.Cripto(senha)

        if addons.VerficaCpf(Cpf) is False:
            return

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

def SeeUsuarios():
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM usuarios")
        coluna = cursor.fetchall()
        for pessoa in coluna:
            print(f"ID:{pessoa[0]}, Nome de perfil: {pessoa[1]} Nome: {pessoa[2]} {pessoa[3]}")
            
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

def PedidoAmizade(NomePerfil, amigo2):
    id_a1 = BuscaIdUsu(NomePerfil)
    id_a2 = BuscaIdUsu(amigo2)

    if id_a1 is None or id_a2 is None:
        print("Um dos amigos não existe")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO amigos (amigo1ID, amigo2ID, status) VALUES(?, ?, ?)",
            (id_a1, id_a2, "Pendente"))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def ListaPedidosAmizade(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    
    if id_usu is None:
        print("não existe")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT amigo1ID FROM amigos WHERE status = ? AND amigo2ID = ?",
            ("Pendente", id_usu))

        amizade = cursor.fetchall()
        for amigos in amizade:
            nome = BuscaNomeUsu(amigos[0])
            print(f"{nome} quer ser seu amigo!\n")

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

        conn.close()

def FazerAmizade(NomePerfil, amigo):
    id_usu = BuscaIdUsu(NomePerfil)
    id_amigo = BuscaIdUsu(amigo)

    if id_usu is None or id_amigo is None:
        print("Não existe")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE amigos SET status = ? WHERE (amigo1ID = ? AND amigo2ID =?) OR (amigo1ID =? AND amigo2ID =?)", ("Amigos", id_usu, id_amigo, id_amigo, id_usu))
        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def VerfAmizade(amigo1, amigo2):
    id_a1 = BuscaIdUsu(amigo1)
    id_a2 = BuscaIdUsu(amigo2)
    if id_a1 == id_a2:
        return True
    
    if id_a1 is None or id_a2 is None:
        print("Um dos amigos não existe")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT * FROM amigos WHERE status = ? AND ((amigo1ID = ? AND amigo2ID = ?) OR (amigo1ID = ? AND amigo2ID = ?))",
            ("Amigos", id_a1, id_a2, id_a2, id_a1))

        amizade = cursor.fetchone()
        if amizade is None:
            return False
        amizade = True

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def ListaAmigos(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT amigo1ID, amigo2ID FROM amigos WHERE status = ? AND ((amigo1ID = ?) OR (amigo2ID = ?))",
            ("Amigos", id_usu, id_usu))

        lista = cursor.fetchall()
        print("Lista de amigos:\n")
        for amigos in lista:
            if amigos[0] == id_usu:
                nome = BuscaNomeUsu(amigos[1])
                print(f"- {nome}")
            else:
                nome = BuscaNomeUsu(amigos[0])
                print(f"- {nome}")

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def ListaGrupos(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT GrupoID FROM UsuGrupo WHERE UsuID = ?",
            (id_usu,))

        lista = cursor.fetchall()
        #print("Lista de grupos:\n")
        for grupo in lista:
            nome = BuscaNomeGrupo(grupo[0], NomePerfil)
            #print(f"- {nome}")
        return lista

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def CriaGrupos(NomeGrupo, NomePerfil):
    id_usuAdd = BuscaIdUsu(NomePerfil)
    if id_usuAdd is None:
        return 
    
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO grupos (NomeGrupo) VALUES(?)",
            (NomeGrupo,))

        conn.commit()
        id_grupo = cursor.lastrowid #pega o id do grupo

        cursor.execute(
            "INSERT INTO UsuGrupo (GrupoID, UsuID, Tipo) VALUES(?, ?, ?)",
            (id_grupo, id_usuAdd, "Criador"))
        
        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")
        return

     #add o criador ao grupo
    
    conn.close()

def AddUsuGrupo(NomeGrupo, NomePerfilAdd, Tipo, NomePerfilAdm):
    id_usuAdd = BuscaIdUsu(NomePerfilAdd)
    id_usu = BuscaIdUsu(NomePerfilAdm)
    amigos = VerfAmizade(NomePerfilAdm, NomePerfilAdd)
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfilAdm)
    if id_usuAdd is None or id_usu is None or amigos is False or id_grupo is None:
        print("deu erro")
        return 
    
    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT UsuID from UsuGrupo WHERE GrupoID = ? and Tipo = ? and UsuID = ?", 
            (id_grupo, "Criador", id_usu))
        
        id_usuAdm = cursor.fetchone()
        if id_usuAdm[0] is None:
            print("Apenas o criador pode adicionar\n")
            return

        cursor.execute(
            "INSERT INTO UsuGrupo (GrupoID, UsuID, Tipo) VALUES(?, ?, ?)",
            (id_grupo, id_usuAdd, Tipo))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def RemoveUsuGrupo(NomeGrupo, NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    if id_grupo is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM UsuGrupo WHERE GrupoID = ? and UsuID = ?", (id_grupo, id_usu))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def SendMensagemPriv(remetente, destinatario, conteudo):
    id_destino = BuscaIdUsu(destinatario)
    id_remetente = BuscaIdUsu(remetente)
    amizade = VerfAmizade(remetente, destinatario)

    if id_destino is None or id_remetente is None or amizade is False:
        print("deu errado")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO mensagem (remetente, destinatario, conteudo, status) VALUES (?, ?, ?,?)",
            (id_remetente, id_destino, conteudo, "Enviada"))

        conn.commit()

        id_mensagem= cursor.lastrowid
        cursor.execute(
            "INSERT INTO CaixaMensagem (MsgID, UsuID) VALUES(?, ?)",
            (id_mensagem, id_destino))
        
        conn.commit()

        print("certo")
        
    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def SendMensagemGr(NomePerfil, GrDestino, conteudo):
    id_remetente = BuscaIdUsu(NomePerfil)
    id_grupo = BuscaIdGrupo(GrDestino, NomePerfil)

    if id_grupo is None or id_remetente is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO mensagem (remetente, GrDestino, conteudo, status) VALUES(?,?,?,?)",
            (id_remetente, id_grupo, conteudo, "Enviada"))

        conn.commit()

        id_mensagem= cursor.lastrowid

        cursor.execute("SELECT UsuID from UsuGrupo WHERE GrupoID = ?", (id_grupo,))
        lista = cursor.fetchall()
        for pessoas in lista:
            if pessoas[0] == id_remetente:
                continue
            cursor.execute(
                "INSERT INTO CaixaMensagem (MsgID, UsuID) VALUES(?, ?)",
                (id_mensagem, pessoas[0]))
        
            conn.commit()

        print("mensagem enviada!")

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def VerNewMensagensPriv(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT DISTINCT remetente FROM mensagem as m JOIN CaixaMensagem as c WHERE m.destinatario = c.UsuID AND m.destinatario = ? AND c.status = ?",
            (id_usu, "NLida"))

        linhas = cursor.fetchall()
        print("\nCaixa de mensagens:\n")
        for mensagem in linhas:
            nome = BuscaNomeUsu(mensagem[0])
            print(f"Nova mensagem de {nome}")

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def VerNewMensagensGrupo(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    if id_usu is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        print("\nCaixa de Grupos:\n")
        cursor.execute(
            "SELECT DISTINCT GrDestino FROM mensagem as m JOIN CaixaMensagem as c WHERE m.MsgID = c.MsgID AND c.UsuID = ? AND c.status = ?",
            (id_usu, "NLida"))

        linhas = cursor.fetchall()
        for mensagens in linhas:
            if mensagens[0] is None:
                return
            nome = BuscaNomeGrupo(mensagens[0], NomePerfil)
            print(f"- {nome}")

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()

def VerMensagensPriv(NomePerfil, amigo):
    id_usu = BuscaIdUsu(NomePerfil)
    id_amigo = BuscaIdUsu(amigo)
    amizade = VerfAmizade(NomePerfil, amigo)
    if id_usu is None or id_amigo is None or amizade is False:
        print("deu errado")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT m.conteudo, DATE_FORMAT(m.criado, '%d/%m/%Y %H:%i') as hora, m.remetente, m.MsgID, m.status" \
            "FROM mensagem m JOIN CaixaMensagem cx on m.MsgID = cx.MsgID AND cx.UsuID = ? " \
            "WHERE (m.destinatario = ? and m.remetente = ?) OR (m.destinatario = ? and m.remetente = ?) AND cx.status <> ? " \
            "ORDER BY criado ASC",
            (id_usu, id_usu, id_amigo, id_amigo, id_usu, "Apagada"))

        linhas = cursor.fetchall()
        print(f"\n-------- Conversa com {amigo} --------\n")
        for mensagem in linhas:
            nome = BuscaNomeUsu(mensagem[2])
            if mensagem[4] == 'Editada':
                print(f"{mensagem[3]}-{nome}: {mensagem[0]} \nem {mensagem[1]} {mensagem[4]}\n")
            else:
                print(f"{mensagem[3]}-{nome}: {mensagem[0]} \nem {mensagem[1]}\n")

            cursor.execute("UPDATE CaixaMensagem SET status = ? WHERE MsgID = ? AND UsuID = ?", ("Lida", mensagem[3], id_usu))
            conn.commit()


    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def VerMensagensGr(NomeGrupo, NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    if id_grupo is None:
        print("A pessoa não está no grupo")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT m.conteudo, m.remetente, DATE_FORMAT(m.criado, '%d/%m/%Y %H:%i') as hora, m.MsgID, m.status " \
            "FROM mensagem m JOIN CaixaMensagem cx ON m.MsgID = cx.MsgID AND cx.UsuID = ? " \
            "WHERE m.GrDestino = ? AND cx.status <> ? " \
            "ORDER BY m.criado ASC",
            (id_usu, id_grupo[0], "Apagada"))

        linhas = cursor.fetchall()
        print(f"\n-------- Conversa no Grupo {NomeGrupo} --------\n")
        for mensagem in linhas:
            nome = BuscaNomeUsu(mensagem[1])
            if mensagem[4] == 'Editada':
                print(f"{mensagem[3]}-{nome}: {mensagem[0]} \nem {mensagem[2]} {mensagem[4]}\n")
            else:
                print(f"{mensagem[3]}-{nome}: {mensagem[0]} \nem {mensagem[2]}\n")

            cursor.execute("UPDATE CaixaMensagem SET status = ? WHERE MsgID = ? AND UsuID = ?", ("Lida", mensagem[3], id_usu))
            conn.commit()

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close() 

def DenunciaUsu(NomePerfil, denunciado, motivo):
    id_denunciante = BuscaIdUsu(NomePerfil)
    id_denunciado = BuscaIdUsu(denunciado)
    amizade = VerfAmizade(NomePerfil, denunciado)
    if id_denunciado is None or id_denunciante is None or amizade is False:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO denuncia (denunciado, motivo, denunciante) VALUES (?, ?, ?)",
            (id_denunciado, motivo, id_denunciante))

        conn.commit()
        print("pessoa denunciada")

    except mariadb.Error as e:
        print(f"Error: {e}")

    conn.close()

def DenunciaGrupo(NomePerfil, denunciado, motivo):
    id_denunciante = BuscaIdUsu(NomePerfil)
    id_denunciado = BuscaIdGrupo(denunciado, NomePerfil)
    if id_denunciado is None or id_denunciante is None:
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO denuncia (GrDenunciado, motivo, denunciante) VALUES (?, ?, ?)",
            (id_denunciado, motivo, id_denunciante))

        conn.commit()
        print("grupo denunciado")

    except mariadb.Error as e:
        print(f"Error: {e}")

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

def DeletaGrupo(NomePerfil, NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)
    id_usu = BuscaIdUsu(NomePerfil)
    if id_grupo is None:
        print("Grupo inexistente")
        return

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT UsuID from UsuGrupo WHERE GrupoID = ? and Tipo = ? and UsuID = ?",
            (id_grupo, "Criador", id_usu))

        id_usuAdm = cursor.fetchone()
        if id_usuAdm is None:
            print("Apenas o criador do grupo pode apagar")
            return

        cursor.execute("DELETE FROM grupos WHERE GrupoID = ?", (id_grupo,))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"erro: {e}")

    conn.close()

def DeletaMensagemPriv(NomePerfil):
    id_usu = BuscaIdUsu(NomePerfil)

def SeeMensagemSelect(NomePerfil, IDMensagem):
    id_usu = BuscaIdUsu(NomePerfil)

    conn = conexao.conection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT m.conteudo, m.remetente, DATE_FORMAT(m.criado, '%d/%m/%Y %H:%i') as hora, m.MsgID, m.GrDestino FROM mensagem m JOIN CaixaMensagem cx ON m.MsgID = cx.MsgID AND cx.UsuID = ? WHERE cx.status <> ? AND m.MsgID = ?",
            (id_usu, "Apagada", IDMensagem))

        linha = cursor.fetchone()
        if linha is None:
            return
        
        print("--------Mensagem escolhida---------\n")
        nome = BuscaNomeUsu(linha[1])
        if linha[4] is None:
            print(f"{linha[3]}-{nome}: {linha[0]}\nem {linha[2]}")
        else:
            nomeGrupo = BuscaNomeGrupo(linha[4], NomePerfil)
            print(f"{linha[3]}-{nome} no {nomeGrupo}: {linha[0]}\nem {linha[2]}")

    except mariadb.Error as e:
        print(f"erro: {e}")

    conn.close()

def AlterMensagem(NomePerfil, Newconteudo, id_mensagem):
    id_usu = BuscaIdUsu(NomePerfil)

    conn = conexao.conection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT MsgID FROM mensagem WHERE remetente = ? AND MsgID = ?", (id_usu, id_mensagem))
        mensagem = cursor.fetchone()
        if mensagem[0] != id_mensagem:
            return

        cursor.execute("UPDATE mensagem SET conteudo = ?, status = ? WHERE MsgID = ?", (Newconteudo, "Editada", id_mensagem))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback()
        print(f"erro: {e}")

    conn.close()

def DeletaMensagem(NomePerfil, IDMensagem):
    id_usu = BuscaIdUsu(NomePerfil)

    conn = conexao.conection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE CaixaMensagem SET status = ? WHERE MsgID = ? and UsuID = ?", ("Apagada", IDMensagem, id_usu))

        conn.commit()

    except mariadb.Error as e:
        conn.rollback
        print(f"erro: {e}")

    conn.close()

def MembrosGrupos(NomePerfil, NomeGrupo):
    id_grupo = BuscaIdGrupo(NomeGrupo, NomePerfil)

    conn = conexao.conection()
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
