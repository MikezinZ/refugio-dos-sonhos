from datetime import datetime

class Pessoa:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self._telefone = telefone
        self._email = email

    def exibir_info(self):
        return f"Nome: {self.nome} | Contato: {self._email}"
    
    @property
    def telefone(self):
        return self._telefone
    
    @telefone.setter
    def telefone(self, novo_telefone):
        if len(novo_telefone) >=8:
            self._telefone = novo_telefone

class Cliente(Pessoa):
    def __init__(self, nome, telefone, email, id_unico):
        super().__init__(nome, telefone, email)
        self.id_unico = id_unico
    
    def exibir_info(self):
        info_base = super().exibir_info()
        return f"[ID: {self.id_unico}] {info_base} | Tel: {self.telefone}"


class Quarto:
    def __init__(self, numero, tipo, preco):
        self.numero = numero
        self.tipo = tipo
        self.preco = preco
        self._disponivel = True

    @property
    def disponivel(self):
        return self._disponivel
    
    def reservar(self):
        if self._disponivel:
            self._disponivel = False
            return True
        return False
    
    def liberar(self):
        self._disponivel = True
    
    def __str__(self):
        status = "Livre" if self._disponivel else "Ocupado"
        return f"Quarto {self.numero} ({self.tipo}) - R${self.preco} - {status}"
    
class Reserva:
    def __init__(self, cliente: Cliente, quarto: Quarto, check_in, check_out):
        self.cliente = cliente
        self.quarto = quarto
        self.check_in = check_in
        self.check_out = check_out
        self.status = "Ativa"

    def cancelar(self):
        self.status = "Cancelada"
        self.quarto.liberar()

class GerenciadorDeReservas:
    def __init__(self):
        self.quartos = []
        self.clientes = []
        self.reservas = []

    def adicionar_quarto(self, quarto):
        self.quartos.append(quarto)

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def criar_reserva(self, cliente_id, numero_quarto, check_in, check_out):
        cliente = next((c for c in self.clientes if c.id_unico == cliente_id), None)
        quarto = next((q for q in self.quartos if q.numero == numero_quarto), None)

        if cliente and quarto and quarto.disponivel:
            quarto.reservar()
            nova_reserva = Reserva(cliente, quarto, check_in, check_out)
            self.reservas.append(nova_reserva)
            return "Reserva realizada com sucesso!"
        return "Erro: Quarto ocupado ou dados inválidos."

    def listar_reservas(self):
        return self.reservas