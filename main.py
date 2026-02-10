import flet as ft
from models import Cliente, Quarto, GerenciadorDeReservas

def main(page: ft.Page):
    page.title = "Refúgio dos Sonhos - Gestão"
    page.scroll = "auto"
    page.theme_mode = "dark"

    gerenciador = GerenciadorDeReservas()
    
    gerenciador.adicionar_quarto(Quarto("101", "Single", 150.0))
    gerenciador.adicionar_quarto(Quarto("102", "Double", 250.0))
    gerenciador.adicionar_quarto(Quarto("201", "Suíte", 500.0))
    
    cliente_teste = Cliente("Miguel", "999991111", "miguel@gmail.com", "10")
    gerenciador.adicionar_cliente(cliente_teste)
    gerenciador.criar_reserva("10", "101", "10/02", "15/02")


    def atualizar_tudo():
        desenhar_quartos()
        desenhar_clientes()
        desenhar_reservas()
        page.update()

    lista_quartos = ft.Row(spacing=10, wrap=True)

    def desenhar_quartos():
        lista_quartos.controls.clear()
        for q in gerenciador.quartos:
            cor = "green" if q.disponivel else "red"
            lista_quartos.controls.append(
                ft.Container(
                    content=ft.Text(f"Nº {q.numero}\n{q.tipo}\nR$ {q.preco}", color="white", text_align="center"),
                    bgcolor=cor, padding=15, border_radius=10, width=120
                )
            )

    c_nome = ft.TextField(label="Nome", width=200)
    c_tel = ft.TextField(label="Telefone", width=200)
    c_email = ft.TextField(label="Email", width=200)
    c_id = ft.TextField(label="ID Único", width=100)
    coluna_clientes = ft.Column()

    def btn_add_cliente_click(e):
        if c_nome.value and c_id.value:
            novo = Cliente(c_nome.value, c_tel.value, c_email.value, c_id.value)
            gerenciador.adicionar_cliente(novo)
            atualizar_tudo()
            c_nome.value = ""; c_tel.value = ""; c_email.value = ""; c_id.value = ""

    def editar_telefone_cliente(cliente, novo_tel):
        cliente.telefone = novo_tel 
        atualizar_tudo()

    def carregar_dados_cliente(cliente):
        c_nome.value = cliente.nome
        c_tel.value = cliente.telefone
        c_email.value = cliente._email
        c_id.value = cliente.id_unico
        page.update()

    def salvar_edicao_cliente(cliente):
        cliente.nome = c_nome.value
        cliente.telefone = c_tel.value 
        cliente._email = c_email.value 
        
        atualizar_tudo()
        c_nome.value = ""; c_tel.value = ""; c_email.value = ""; c_id.value = ""
        page.update()

    def desenhar_clientes():
        coluna_clientes.controls.clear()
        if not gerenciador.clientes:
            coluna_clientes.controls.append(ft.Text("Nenhum cliente cadastrado.", italic=True))
    
        for c in gerenciador.clientes:
            coluna_clientes.controls.append(
                ft.Column([
                    ft.Text(c.exibir_info(), weight="bold"),
                    ft.Row([
                        ft.Button("1. Carregar Dados", on_click=lambda e, cl=c: carregar_dados_cliente(cl)),
                        ft.Button("2. Salvar Alterações", on_click=lambda e, cl=c: salvar_edicao_cliente(cl), color="blue")
                    ]),
                    ft.Divider(height=10, color="transparent")
                ])
            )

    res_id_cliente = ft.TextField(label="ID Cliente", width=150)
    res_num_quarto = ft.TextField(label="Nº Quarto", width=150)
    res_feedback = ft.Text(weight="bold")
    coluna_reservas = ft.Column()

    def btn_reservar_click(e):
        res = gerenciador.criar_reserva(res_id_cliente.value, res_num_quarto.value, "10/02", "15/02")
        res_feedback.value = res
        atualizar_tudo()

    def cancelar_reserva_click(reserva):
        reserva.cancelar()
        atualizar_tudo()

    def desenhar_reservas():
        coluna_reservas.controls.clear()
        if not gerenciador.reservas:
            coluna_reservas.controls.append(ft.Text("Nenhuma reserva ativa no momento.", color="white54"))
        for r in gerenciador.reservas:
            coluna_reservas.controls.append(
                ft.Row([
                    ft.Text(f"Reserva: Q-{r.quarto.numero} | Hóspede: {r.cliente.nome} | {r.status}"),
                    ft.ElevatedButton("Cancelar", on_click=lambda e, res=r: cancelar_reserva_click(res), color="red")
                ])
            )

    page.add(
        ft.Text("Refúgio dos Sonhos - Dashboard", size=32, weight="bold", color="blue"),
        
        ft.Text("1. Monitor de Quartos (Status)", size=22, weight="bold"),
        lista_quartos,
        
        ft.Divider(),
        
        ft.Text("2. Cadastro de Clientes", size=22, weight="bold"),
        ft.Row([c_nome, c_tel, c_email, c_id]),
        ft.ElevatedButton("Cadastrar", on_click=btn_add_cliente_click),
        coluna_clientes,
        
        ft.Divider(),
        
        ft.Text("3. Formulário de Reserva", size=22, weight="bold"),
        ft.Row([res_id_cliente, res_num_quarto]),
        ft.ElevatedButton("Confirmar Reserva", on_click=btn_reservar_click),
        res_feedback,
        
        ft.Divider(),
        
        ft.Text("4. Visualização de Reservas", size=22, weight="bold"),
        coluna_reservas
    )

    atualizar_tudo()

ft.run(main)