#GlitchTracker - SISTEMA DE TI

#Nome: Leandro Pimentel Boeriz


from datetime import datetime, timedelta
import os

ArquivoBugs = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FilaBugs.txt")

class Bug:
    def __init__(self, descricao, sla_limite):
        self.descricao = descricao
        self.sla_limite = sla_limite
        self.alerta = None

    def definir_alerta(self, alerta):
        self.alerta = alerta

fila_bugs = []


def carregar_fila():
    fila_bugs.clear()
    try:
        with open(ArquivoBugs, 'r') as arqEntr:
            parte1 = arqEntr.readline().strip()
            while parte1 != '':
                parte2 = arqEntr.readline().strip()
                parte3 = arqEntr.readline().strip()

                parte2 = datetime.strptime(parte2, "%Y-%m-%d %H:%M:%S")
                if parte3 != "None":
                    parte3 = datetime.strptime(parte3, "%Y-%m-%d %H:%M:%S")
                else:
                    parte3 = None

                bug = Bug(parte1, parte2)
                bug.definir_alerta(parte3)
                fila_bugs.append(bug)
                parte1 = arqEntr.readline().strip()  # Lê a próxima descrição
    except FileNotFoundError:
        print("[AVISO] Nenhum chamado anterior encontrado. Um novo arquivo será criado.")
    except Exception as e:
        print(f"[ERRO] Falha ao carregar a fila de chamados: {e}")

# Função para salvar a fila de chamados no arquivo
def salvar_fila():
    with open(ArquivoBugs, 'w') as arq:
        for b in fila_bugs:
            arq.write(f"{b.descricao}\n")
            arq.write(f"{b.sla_limite}\n")
            arq.write(f"{b.alerta}\n")

# Função para reportar um novo bug (Adicionar)
def reportar_bug():
    descricao = input("Descreva o bug e sua criticidade (ex: Erro 500 no checkout - Crítico): ").strip()
    if not descricao:
        print("[ERRO] Informe uma descrição para abrir o chamado.")
        return

    try:
        # Converte o prazo limite de SLA para objeto datetime
        sla_limite = datetime.strptime(input("Qual o prazo limite para a resolução? (formato: DD/MM/AAAA): "), "%d/%m/%Y")
    except ValueError:
        print("[ERRO] Data de SLA inválida! Chamado não foi aberto.")
        return

    bug = Bug(descricao, sla_limite)

    if input("Deseja programar um alerta interno para este chamado? (sim/não): ").lower() == "sim":
        try:
            # Converte o alerta para objeto datetime
            alerta = datetime.strptime(input("Quando a equipe deve ser alertada? (formato: DD/MM/AAAA HH:MM): "), "%d/%m/%Y %H:%M")
            bug.definir_alerta(alerta)
        except ValueError:
            print("[AVISO] Formato de alerta inválido. Nenhum alerta foi anexado.")

    fila_bugs.append(bug)
    with open(ArquivoBugs, "a") as arq:
        arq.write(f"{bug.descricao}\n{bug.sla_limite}\n{bug.alerta}\n")
    print("[SUCESSO] Chamado registrado e enviado para a fila de desenvolvimento.")

# Função para atualizar detalhes do bug (Editar)
def atualizar_bug():
    carregar_fila()

    if not fila_bugs:
        print("[AVISO] Fila vazia. Não há chamados para atualizar.")
        return

    print("\n--- Selecione o Chamado para Atualização ---")
    for i, bug in enumerate(fila_bugs):
        print(f"{i+1} - {bug.descricao} [SLA: {bug.sla_limite.strftime('%d/%m/%Y')}]")

    try:
        indice = int(input("\nDigite o número do chamado que deseja atualizar: ")) - 1
    except ValueError:
        print("[ERRO] Entrada inválida.")
        return

    if 0 <= indice < len(fila_bugs):
        bug = fila_bugs[indice]

        print(f"Descrição atual: '{bug.descricao}'")
        nova_descricao = input("Nova descrição (Deixe em branco para manter a mesma): ").strip()
        if len(nova_descricao) > 0:
            bug.descricao = nova_descricao

        print(f"Prazo de SLA atual: '{bug.sla_limite.strftime('%d/%m/%Y')}'")
        novo_sla = input("Novo prazo de SLA (formato: DD/MM/AAAA ou Enter para manter): ").strip()
        if novo_sla:
            try:
                bug.sla_limite = datetime.strptime(novo_sla, "%d/%m/%Y")
            except ValueError:
                print("[ERRO] Formato inválido. Prazo original mantido.")

        if input("Deseja atualizar o alerta deste chamado? (sim/não): ").lower() == "sim":
            try:
                novo_alerta = datetime.strptime(input("Digite o novo horário do alerta (formato: DD/MM/AAAA HH:MM): "), "%d/%m/%Y %H:%M")
                bug.definir_alerta(novo_alerta)
            except ValueError:
                print("[ERRO] Formato inválido. Alerta original mantido.")

        print("[SUCESSO] Detalhes do chamado atualizados!")
        salvar_fila()
    else:
        print("[ERRO] Número de chamado inexistente.")

# Função para encerrar chamado resolvido (Remover)
def encerrar_chamado():
    carregar_fila()

    if not fila_bugs:
        print("[AVISO] Fila vazia. Nenhum bug pendente para encerrar.")
        return

    print("\n--- Selecione o Chamado para Encerramento ---")
    for i, bug in enumerate(fila_bugs):
        print(f"{i+1} - {bug.descricao}")

    try:
        indice = int(input("\nDigite o número do chamado que foi resolvido: ")) - 1
    except ValueError:
        print("[ERRO] Entrada inválida.")
        return

    if 0 <= indice < len(fila_bugs):
        bug_removido = fila_bugs.pop(indice)
        print(f"[SUCESSO] Chamado '{bug_removido.descricao}' foi encerrado!")
        salvar_fila()
    else:
        print("[ERRO] Número de chamado inválido.")

# Função para exibir a fila de bugs pendentes
def exibir_bugs_pendentes():
    carregar_fila()

    if not fila_bugs:
        print("[INFO] Excelente! Não há bugs pendentes na fila.")
    else:
        print("\n=================================================")
        print("          FILA DE BUGS PENDENTES                 ")
        print("=================================================")
        for bug in fila_bugs:
            print(f"• Erro/Criticidade: {bug.descricao}")
            print(f"  Prazo Limite SLA: {bug.sla_limite.strftime('%d/%m/%Y')}")
            if bug.alerta:
                print(f"  Alerta Interno:   {bug.alerta.strftime('%d/%m/%Y %H:%M')}")
            print("-" * 50)

# Função para verificar alertas críticos de SLA (Próxima hora)
def verificar_alertas_sla():
    carregar_fila()

    if not fila_bugs:
        print("[INFO] Sem chamados abertos para monitoramento.")
        return

    agora = datetime.now()
    alertas_encontrados = False

    for bug in fila_bugs:
        if bug.alerta and agora <= bug.alerta <= agora + timedelta(hours=1):
            if not alertas_encontrados:
                print("\n⚠️ [ALERTA CRÍTICO] CHAMADOS COM PRAZO EXPIRANDO NA PRÓXIMA HORA:")
                print("=" * 50)
            print(f"🚨 Chamado: {bug.descricao}")
            print(f"   Horário Limite: {bug.alerta.strftime('%d/%m/%Y %H:%M')}")
            print("-" * 50)
            alertas_encontrados = True

    if not alertas_encontrados:
        print("[INFO] Nenhum alerta de SLA programado para a próxima hora.")

# Loop principal do sistema GlitchTracker
while True:
    print("\n========================================= ")
    print("          GLITCHTRACKER - SISTEMA DE TI       ")
    print("========================================= ")
    print(" 1. Reportar Novo Bug / Abrir Chamado")
    print(" 2. Atualizar Detalhes do Bug (Editar)")
    print(" 3. Encerrar Chamado Resolvido (Remover)")
    print(" 4. Exibir Fila de Bugs Pendentes")
    print(" 5. Alertar Chamados Próximos do Limite (SLA)")
    print(" 0. Fechar Sistema (Sair)")
    print("========================================= ")

    opcao = input(" Escolha o número de uma opção: ")
    print()

    if opcao == "1":
        reportar_bug()
    elif opcao == "2":
        atualizar_bug()
    elif opcao == "3":
        encerrar_chamado()
    elif opcao == "4":
        exibir_bugs_pendentes()
    elif opcao == "5":
        verificar_alertas_sla()
    elif opcao == "0":
        print("Desligando o GlitchTracker. Sistema encerrado!")
        break
    else:
        print("[ERRO] Opção inválida. Digite um número do menu de 0 a 5.")
