"""Cria o banco local com dados FICTÍCIOS para demonstração e capturas de tela."""
from datetime import date, time

from app import create_app
from app.extensions import db
from app.models import Atividade, Espaco, Inscricao, Participante, Reserva, Usuario

app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()

    admin = Usuario(nome="Admin Demonstração", email="admin@demo.com", perfil="administrativo")
    admin.set_senha("demo12345")
    db.session.add(admin)

    quadra = Espaco(nome="Quadra Poliesportiva", tipo="quadra")
    sala = Espaco(nome="Sala 1", tipo="sala")
    audit = Espaco(nome="Auditório", tipo="auditorio")
    futsal = Atividade(nome="Futsal Iniciante", vagas=2)
    volei = Atividade(nome="Vôlei Adulto", vagas=3)
    violao = Atividade(nome="Oficina de Violão", vagas=8)
    pessoas = [Participante(nome=f"Participante {i}", data_nascimento=date(1995, 1, i)) for i in range(1, 8)]
    db.session.add_all([quadra, sala, audit, futsal, volei, violao] + pessoas)
    db.session.commit()

    # Inscrições fictícias: Vôlei lotado (3/3), Futsal com 1 vaga livre, Violão com 5 livres.
    for p in pessoas[:3]:
        db.session.add(Inscricao(id_participante=p.id_participante, id_atividade=volei.id_atividade))
    db.session.add(Inscricao(id_participante=pessoas[3].id_participante, id_atividade=futsal.id_atividade))
    for p in pessoas[4:7]:
        db.session.add(Inscricao(id_participante=p.id_participante, id_atividade=violao.id_atividade))

    # Quadra ocupada pelo Vôlei, terça 17/11/2026, das 18h às 19h.
    db.session.add(Reserva(id_espaco=quadra.id_espaco, id_atividade=volei.id_atividade,
                           data=date(2026, 11, 17), hora_inicio=time(18), hora_fim=time(19),
                           id_criador=1))
    db.session.commit()
    print("Pronto. Login: admin@demo.com | senha: demo12345 (dados fictícios)")
