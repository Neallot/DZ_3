import pytest

import view as v


# Проверяем данные без ошибок
def test_contact_creation_0(monkeypatch):
    # Готовим список ответов в том порядке, в котором их ждет функция
    user_inputs = iter(['3', "Антон", '1234567890', 'comment'])

    # Подменяем input на функцию, которая по очереди берет элементы из iter
    monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

    # Вызываем функцию и проверяем результат
    result_id, result_name, result_number, result_comment = v.contact_creation(
        {'1': {'Имя': 'Name', 'Номер': '+79999999999', 'Комментарий': 'Отсутствует'},
         '2': {'Имя': 'No', 'Номер': '+78888888888', 'Комментарий': ''},
         '3': {'Имя': 'Wrong', 'Номер': '+77777777777', 'Комментарий': 'Пусто'}, })
    assert result_id == '3'
    assert result_name == "Антон"
    assert result_number == '+71234567890'
    assert result_comment == 'comment'


# Проверяем данные с пустым комментарием
def test_contact_creation_1(monkeypatch):
    # Готовим список ответов в том порядке, в котором их ждет функция
    user_inputs = iter(['3', "Антон", '1234567890', ''])

    # Подменяем input на функцию, которая по очереди берет элементы из iter
    monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

    # Вызываем функцию и проверяем результат
    result_id, result_name, result_number, result_comment = v.contact_creation(
        {'1': {'Имя': 'Name', 'Номер': '+79999999999', 'Комментарий': 'Отсутствует'},
         '2': {'Имя': 'No', 'Номер': '+78888888888', 'Комментарий': ''},
         '3': {'Имя': 'Wrong', 'Номер': '+77777777777', 'Комментарий': 'Пусто'}, })
    assert result_id == '3'
    assert result_name == "Антон"
    assert result_number == '+71234567890'
    assert result_comment == ''


# Проверяем запись существующего ID
def test_contact_creation_2(monkeypatch):
    # Готовим список ответов в том порядке, в котором их ждет функция
    user_inputs = iter(['1', "Антон", '1234567890', 'comment'])

    # Подменяем input на функцию, которая по очереди берет элементы из iter
    monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

    # Вызываем функцию и проверяем результат
    with pytest.raises(StopIteration):
        v.contact_creation({'1': {'Имя': 'Name', 'Номер': '+79999999999', 'Комментарий': 'Отсутствует'},
                            '2': {'Имя': 'No', 'Номер': '+78888888888', 'Комментарий': ''},
                            '3': {'Имя': 'Wrong', 'Номер': '+77777777777', 'Комментарий': 'Пусто'}, })
