from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from main import app, get_db
from models import ProdutoDB, AlunoDB


client = TestClient(app)


def test_listar_produtos_com_mock():

    db_mock = MagicMock()

    db_mock.query.return_value.all.return_value = [
        ProdutoDB(
            id=1,
            nome='Teclado',
            preco=89.90,
            quantidade=15
        )
    ]

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.get('/produtos')

    assert resposta.status_code == 200
    assert resposta.json()[0]['nome'] == 'Teclado'

    app.dependency_overrides.clear()


def test_criar_produto_com_mock():

    db_mock = MagicMock()

    def simular_refresh(produto):
        produto.id = 1

    db_mock.refresh.side_effect = simular_refresh

    app.dependency_overrides[get_db] = lambda: db_mock

    novo_produto = {
        'nome': 'Monitor',
        'preco': 799.90,
        'quantidade': 5
    }

    resposta = client.post('/produtos', json=novo_produto)

    assert resposta.status_code == 201
    assert resposta.json()['nome'] == 'Monitor'

    db_mock.add.assert_called_once()
    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()


def test_obter_produto_com_mock():

    db_mock = MagicMock()

    db_mock.query.return_value.filter.return_value.first.return_value = ProdutoDB(
        id=1,
        nome='Teclado',
        preco=89.90,
        quantidade=15
    )

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.get('/produtos/1')

    assert resposta.status_code == 200
    assert resposta.json()['id'] == 1
    assert resposta.json()['nome'] == 'Teclado'

    app.dependency_overrides.clear()


def test_remover_produto_com_mock():

    db_mock = MagicMock()

    produto = ProdutoDB(
        id=1,
        nome='Teclado',
        preco=89.90,
        quantidade=15
    )

    db_mock.query.return_value.filter.return_value.first.return_value = produto

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.delete('/produtos/1')

    assert resposta.status_code == 204

    db_mock.delete.assert_called_once_with(produto)
    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()


def test_atualizar_produto_com_mock():

    db_mock = MagicMock()

    produto = ProdutoDB(
        id=1,
        nome='Teclado',
        preco=89.90,
        quantidade=15
    )

    db_mock.query.return_value.filter.return_value.first.return_value = produto

    def simular_refresh(produto):
        pass

    db_mock.refresh.side_effect = simular_refresh

    app.dependency_overrides[get_db] = lambda: db_mock

    dados_atualizados = {
        'nome': 'Teclado Gamer',
        'preco': 129.90,
        'quantidade': 20
    }

    resposta = client.put(
        '/produtos/1',
        json=dados_atualizados
    )

    assert resposta.status_code == 200
    assert resposta.json()['nome'] == 'Teclado Gamer'
    assert resposta.json()['preco'] == 129.90
    assert resposta.json()['quantidade'] == 20

    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()


def test_listar_alunos_com_mock():

    db_mock = MagicMock()

    db_mock.query.return_value.all.return_value = [
        AlunoDB(
            id=1,
            nome='João',
            matricula=123456,
            curso='Informática',
            email='joao@email.com'
        )
    ]

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.get('/alunos')

    assert resposta.status_code == 200
    assert resposta.json()[0]['nome'] == 'João'

    app.dependency_overrides.clear()


def test_matricular_aluno_com_mock():

    db_mock = MagicMock()

    def simular_refresh(aluno):
        aluno.id = 1

    db_mock.refresh.side_effect = simular_refresh

    app.dependency_overrides[get_db] = lambda: db_mock

    novo_aluno = {
        'nome': 'Maria',
        'matricula': 654321,
        'curso': 'Informática',
        'email': 'maria@email.com'
    }

    resposta = client.post('/alunos', json=novo_aluno)

    assert resposta.status_code == 201
    assert resposta.json()['nome'] == 'Maria'

    db_mock.add.assert_called_once()
    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()


def test_obter_aluno_com_mock():

    db_mock = MagicMock()

    db_mock.query.return_value.filter.return_value.first.return_value = AlunoDB(
        id=1,
        nome='João',
        matricula=123456,
        curso='Informática',
        email='joao@email.com'
    )

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.get('/alunos/1')

    assert resposta.status_code == 200
    assert resposta.json()['id'] == 1
    assert resposta.json()['nome'] == 'João'

    app.dependency_overrides.clear()


def test_remover_aluno_com_mock():

    db_mock = MagicMock()

    aluno = AlunoDB(
        id=1,
        nome='João',
        matricula=123456,
        curso='Informática',
        email='joao@email.com'
    )

    db_mock.query.return_value.filter.return_value.first.return_value = aluno

    app.dependency_overrides[get_db] = lambda: db_mock

    resposta = client.delete('/alunos/1')

    assert resposta.status_code == 204

    db_mock.delete.assert_called_once_with(aluno)
    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()


def test_atualizar_aluno_com_mock():

    db_mock = MagicMock()

    aluno = AlunoDB(
        id=1,
        nome='João',
        matricula=123456,
        curso='Informática',
        email='joao@email.com'
    )

    db_mock.query.return_value.filter.return_value.first.return_value = aluno

    def simular_refresh(aluno):
        pass

    db_mock.refresh.side_effect = simular_refresh

    app.dependency_overrides[get_db] = lambda: db_mock

    dados_atualizados = {
        'nome': 'João Atualizado',
        'matricula': 999999,
        'curso': 'Desenvolvimento de Sistemas',
        'email': 'joaoatualizado@email.com'
    }

    resposta = client.put(
        '/alunos/1',
        json=dados_atualizados
    )

    assert resposta.status_code == 200
    assert resposta.json()['nome'] == 'João Atualizado'
    assert resposta.json()['matricula'] == 999999
    assert resposta.json()['curso'] == 'Desenvolvimento de Sistemas'
    assert resposta.json()['email'] == 'joaoatualizado@email.com'

    db_mock.commit.assert_called_once()

    app.dependency_overrides.clear()