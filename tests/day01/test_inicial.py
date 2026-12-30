import pytest

from python_ia.day01.saudacao import saudacao


def test_saudacao_padrao():
    assert saudacao() == "Hello, World!"


@pytest.mark.parametrize(
    ("nome", "esperado"),
    [("Ana", "Hello, Ana!"), ("Python", "Hello, Python!")],
)
def test_saudacao_com_nome(nome, esperado):
    assert saudacao(nome) == esperado
    