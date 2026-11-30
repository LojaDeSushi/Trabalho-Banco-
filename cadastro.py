import addons as addons
import mariadb, conexao, usuario, adm

#Opções de Login e cadastro iniciais

def LoginUsu(NomePerfil, senha):
    conn = conexao.conectionUsu()
    cursor = conn.cursor()
    try:
        id_usu = usuario.BuscaIdUsu(NomePerfil) #verifica se o usuário existe
        if id_usu is None:
            print("Perfil não existe")
            return None

        cursor.execute("SELECT senha, nome, status FROM usuarios WHERE UsuID = ?", (id_usu,))

        verdadeira = cursor.fetchone()
        verifica = addons.DesCripto(senha, verdadeira[0]) #verifica se a senha é correta
        if verifica is False:
            print("Senha errada")
            return

        if verdadeira[2] == 'Inativo':
            print("Perfil inativo")
            return

        else:
            print(f"Bem vindo {verdadeira[1]}")
            return NomePerfil

    except mariadb.Error as e:
        print(f"Erro: {e}")

    conn.close()

def LoginAdm(Nome, senha):
    conn = conexao.conectionAdm()
    cursor = conn.cursor()

    try:
        id_adm = adm.BuscaIdAdm(Nome) #verifica se o adm existe
        if id_adm is None:
            print("Adm inexistente")
            return None

        cursor.execute("SELECT senha, NomeAdm FROM Admin WHERE AdmID = ?", (id_adm,))

        verdadeira = cursor.fetchone()
        verifica = addons.DesCripto(senha, verdadeira[0]) #verifica se a senha é correta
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
    conn = conexao.conectionUsu()
    cursor = conn.cursor()
    try:
        senha = addons.Cripto(senha) #criptografia da senha

        if addons.VerficaCpf(Cpf) is False: #verifica se o cpf é falso matematicamente
            return "errado"

        cursor.execute(
            "INSERT INTO usuarios (NomePerfil, nome, sobrenome, CPF, senha) VALUES(?, ?, ?, ?, ?)",
            (NomePerfil, Nome, Sobrenome, Cpf, senha))
        
        conn.commit()
        print(f"Perfil {NomePerfil} de {Nome} criado!")
        return NomePerfil

    except mariadb.Error as e:
        conn.rollback()
        print(f"Erro: {e}")

    conn.close()
