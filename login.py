import teste

def MenuLogin():
    print("-------- Menu inicial ---------\n")
    print("[1] - Fazer login\n[2] - Cadastro\n[3] - Adminstração\n")
    resp = 0
    while resp < 1 or resp > 3:
        resp = int(input("Sua escolha: "))

    if resp == 1:
        usuario = teste.loginUsu()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 2:
        usuario = teste.cadastro()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 3:
        usuario = teste.loginAdm()
        if usuario is not None:
            MenuAdm(usuario)


#------------Menu Cliente------------
def MenuOps(NomePerfil):
    print(f"\n-------- Pagina de {NomePerfil} --------")
    while True:
        print("[1] - Caixa de entrada\n[2] - Ver mensagem\n[3] - Enviar mensagem\n"
        "[4] - Ver pedidos de amizade\n[5] - Mandar pedido de amizade\n[6] - Lista\n[7] - Denunciar\n"
        "[8] - Criar grupo\n[9] - Desativar Grupo\n[10] - Deletar Grupo\n[11] - Add Pessoa Grupo\n[12] - Remover pessoa grupo\n[13] - Participantes\n"
        "[14] - Deletar mensagem\n[15] - Alterar mensagem\n[99] - Sair")
        resp = int(input("Sua escolha: "))

        if resp == 99:
            print("Byee!")
            break
        
        if resp == 1: #caixa mensagem
            teste.NovasMsgGr(NomePerfil)
            teste.NovasMsgPriv(NomePerfil)

        if resp == 2: #ver mensagens
            tipo = int(input("\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                teste.ListaGrupos(NomePerfil)
                teste.SeeMensagensGr(NomePerfil)
            if tipo == 2:
                teste.ListaAmigos(NomePerfil)
                teste.SeeMensagensPriv(NomePerfil)

        if resp == 3: #enviar mensagem
            tipo = int(input("\nEnviar mensagens!\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                teste.SendMensagemGr(NomePerfil)
            if tipo == 2:
                teste.SendMensagemPriv(NomePerfil)

        if resp == 4: #pedidos de amizade
            lista = teste.VerListaPedidos(NomePerfil)
            if lista is not None:
                teste.FazerAmizade(NomePerfil)

        if resp == 5: #mandar pedidos de amizade
            teste.MandarPedidoAmigos(NomePerfil)

        if resp == 6: #lista de grupos de amigos
            teste.ListaAmigos(NomePerfil)
            teste.ListaGrupos(NomePerfil)

        if resp == 7: #denunciar
            teste.Denuncias(NomePerfil)

        if resp == 8: #Criar e add pessoas
            teste.CriaGrupo(NomePerfil)
            teste.AddUsuGrupo(NomePerfil)

        if resp == 9: 
            teste.DesativaGrupo(NomePerfil)

        if resp == 10: #deletar grupo
            teste.DeletaGrupo(NomePerfil)

        if resp == 11: #add pessoas
            teste.AddUsuGrupo(NomePerfil)

        if resp == 12: #remover pessoas
            teste.RemoverUsuGrupo(NomePerfil)

        if resp == 13: #participantes do grupo
            teste.ParticipantesGrupo(NomePerfil)

        if resp == 14: #deletar mensagem
            teste.DeletarMensagem(NomePerfil)

        if resp == 15: #alterar mensagem
            teste.AlterarMensagem(NomePerfil)

        input("\npressione enter para voltar ao menu\n")
    
#------------Menu Admin---------------
def MenuAdm(Nome):
    print(f"\n-------- Pagina de {Nome} --------\n")
    while True:
        print("[1] - Add Administrador\n[2] - Lista Usuários\n[3] - Lista Grupos\n[4]- Membros de Grupo\n[5]- Desativar\n" \
        "[6]- Remover Pessoa Grupo\n[7] - Consultas\n[99] - Sair")

        resp = int(input("Sua escolha: "))
        
        if resp == 99:
            print("Byee!")
            break

        if resp == 1:
            teste.AddAdm()

        if resp == 2:
            teste.ListaUsuarios()

        if resp == 3:
            teste.ListaGruposAdm()

        if resp == 4:
            teste.MembrosGrupo()

        if resp == 5:
            tipo = int(input("\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                teste.DesativaGrupoAdm()
            if tipo == 2:
                teste.DesativaUsu()

        if resp == 6:
            teste.RemovePessoaGrupo()

        if resp == 7:
            while True:
                print("-----------Menu de consultas--------")
                print("[1]- Denunciados\n[2] - Motivos denuncias\n[3]- Percentual de mensagens\n[4] - Pessoa mais amigos\n[5] - Usuarios por grupo\n[6] - Pessoas mais grupos\n[7] - Pessoa mais inativa\n[8] - Quantidade de mensagens em um tempo\n[99] - retornar ao menu\n")

                consul = int(input("Sua escolha: "))

                if consul == 99:
                    break

                if consul == 1:
                    teste.GrDenunciados()
                    teste.PessoasDenunciadas()

                if consul == 2:
                    teste.MotivosGrupos()
                    teste.MotivosPessoas()

                if consul == 3:
                    teste.PercentualMsg()

                if consul == 4:
                    teste.MaisAmigo()

                if consul == 5:
                    teste.QuantiPessoasGrupo()

                if consul == 6:
                    teste.MaisGrupos()

                if consul == 7:
                    teste.PessoaInativa()

                if consul == 8: 
                    teste.TempoMsgPessoa()

                input("\npressione enter para o menu de consultas")

        input("\npressione enter para voltar ao menu\n")

    
def main():
    MenuLogin()

main()