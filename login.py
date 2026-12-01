import opcoes

def MenuLogin():
    print("-------- Menu inicial ---------\n")
    print("[1] - Fazer login\n[2] - Cadastro\n[3] - Adminstração\n")
    resp = 0
    while resp < 1 or resp > 3:
        resp = int(input("Sua escolha: "))

    if resp == 1:
        usuario = opcoes.loginUsu()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 2:
        usuario = opcoes.Cadastro()
        if usuario is not None:
            MenuOps(usuario)

    if resp == 3:
        usuario = opcoes.loginAdm()
        if usuario is not None:
            MenuAdm(usuario)


#------------Menu Cliente------------
def MenuOps(NomePerfil):
    print(f"\n-------- Pagina de {NomePerfil} --------")
    while True:
        print("[1] - Caixa de entrada\n[2] - Ver mensagem\n[3] - Enviar mensagem\n"
        "[4] - Ver pedidos de amizade\n[5] - Mandar pedido de amizade\n[6] - Lista\n[7] - Denunciar\n"
        "[8] - Criar grupo\n[9] - Desativar/Ativar Grupo\n[10] - Deletar Grupo\n[11] - Add Pessoa Grupo\n[12] - Remover pessoa grupo\n[13] - Participantes\n"
        "[14] - Deletar mensagem\n[15] - Alterar mensagem\n[16] - Desativar Perfil\n[99] - Sair")
        resp = int(input("Sua escolha: "))

        if resp == 99:
            print("Byee!")
            break
        
        if resp == 1: #caixa mensagem
            opcoes.NovasMsgGr(NomePerfil)
            opcoes.NovasMsgPriv(NomePerfil)

        if resp == 2: #ver mensagens
            tipo = int(input("\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                opcoes.ListaGrupos(NomePerfil)
                opcoes.SeeMensagensGr(NomePerfil)
            if tipo == 2:
                opcoes.ListaAmigos(NomePerfil)
                opcoes.SeeMensagensPriv(NomePerfil)

        if resp == 3: #enviar mensagem
            tipo = int(input("\nEnviar mensagens!\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                opcoes.SendMensagemGr(NomePerfil)
            if tipo == 2:
                opcoes.SendMensagemPriv(NomePerfil)

        if resp == 4: #pedidos de amizade
            lista = opcoes.VerListaPedidos(NomePerfil)
            if lista is not None:
                opcoes.FazerAmizade(NomePerfil)

        if resp == 5: #mandar pedidos de amizade
            opcoes.MandarPedidoAmigos(NomePerfil)

        if resp == 6: #lista de grupos de amigos
            opcoes.ListaAmigos(NomePerfil)
            opcoes.ListaGrupos(NomePerfil)

        if resp == 7: #denunciar
            opcoes.Denuncias(NomePerfil)

        if resp == 8: #Criar e add pessoas
            opcoes.CriaGrupo(NomePerfil)
            opcoes.AddUsuGrupo(NomePerfil)

        if resp == 9: #desativar ou ativar grupo
            tipo = int(input("\n[1] - Desativar\n[2] - Ativar\nQual? "))
            if tipo == 1:
                opcoes.DesativaGrupo(NomePerfil)
            if tipo == 2:
                opcoes.AtivaGrupo(NomePerfil)

        if resp == 10: #deletar grupo
            opcoes.DeletaGrupo(NomePerfil)

        if resp == 11: #add pessoas
            opcoes.AddUsuGrupo(NomePerfil)

        if resp == 12: #remover pessoas
            opcoes.RemoverUsuGrupo(NomePerfil)

        if resp == 13: #participantes do grupo
            opcoes.ParticipantesGrupo(NomePerfil)

        if resp == 14: #deletar mensagem
            opcoes.DeletarMensagem(NomePerfil)

        if resp == 15: #alterar mensagem
            opcoes.AlterarMensagem(NomePerfil)

        if resp == 16:
            opcoes.DesativaPerfil(NomePerfil)
            break

        input("\npressione enter para voltar ao menu\n")
    
#------------Menu Admin---------------
def MenuAdm(Nome):
    print(f"\n-------- Pagina de {Nome} --------\n")
    while True:
        print("[1] - Add Administrador\n[2] - Lista Usuários\n[3] - Lista Grupos\n[4] - Membros de Grupo\n[5] - Desativar\n" \
        "[6] - Remover Pessoa Grupo\n[7] - Consultas\n[99] - Sair")

        resp = int(input("Sua escolha: "))
        
        if resp == 99:
            print("Byee!")
            break

        if resp == 1:
            opcoes.AddAdm()

        if resp == 2:
            opcoes.ListaUsuariosAdm()

        if resp == 3:
            opcoes.ListaGruposAdm()

        if resp == 4:
            opcoes.MembrosGrupoAdm()

        if resp == 5:
            tipo = int(input("\n[1] - Grupos\n[2] - Privadas\nQual? "))
            if tipo == 1:
                opcoes.DesativaGrupoAdm()
            if tipo == 2:
                opcoes.DesativaUsuAdm()

        if resp == 6:
            opcoes.RemovePessoaGrupoAdm()

        if resp == 7:
            while True:
                print("-----------Menu de consultas--------")
                print("[1]- Denunciados\n[2] - Motivos denuncias\n[3]- Percentual de mensagens\n[4] - Pessoa mais amigos\n[5] - Usuarios por grupo\n[6] - Pessoas mais grupos\n[7] - Pessoa mais inativa\n[8] - Quantidade de mensagens em um tempo\n[99] - retornar ao menu\n")

                consul = int(input("Sua escolha: "))

                if consul == 99:
                    break

                if consul == 1:
                    opcoes.GrDenunciados()
                    opcoes.PessoasDenunciadas()

                if consul == 2:
                    opcoes.MotivosGrupos()
                    opcoes.MotivosPessoas()

                if consul == 3:
                    opcoes.PercentualMsg()

                if consul == 4:
                    opcoes.MaisAmigo()

                if consul == 5:
                    opcoes.QuantiPessoasGrupo()

                if consul == 6:
                    opcoes.MaisGrupos()

                if consul == 7:
                    opcoes.PessoaInativa()

                if consul == 8: 
                    opcoes.TempoMsgPessoa()

                input("\npressione enter para o menu de consultas")

        input("\npressione enter para voltar ao menu\n")

    
def main():
    MenuLogin()

main()