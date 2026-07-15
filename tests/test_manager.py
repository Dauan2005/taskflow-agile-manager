import pytest
from src.manager import TaskManager


def test_create_task():
    manager = TaskManager()
    task = manager.create_task("Estudar Engenharia de Software", "Alta")
    
    assert task.id == 1
    assert task.title == "Estudar Engenharia de Software"
    assert task.priority == "Alta"
    assert task.status == "A Fazer"
    assert len(manager.list_tasks()) == 1


def test_create_task_empty_title():
    manager = TaskManager()
    with pytest.raises(ValueError):
        manager.create_task("   ")


def test_update_task_status():
    manager = TaskManager()
    task = manager.create_task("Fazer relatório da TSTI", "Alta")
    
    # Atualiza para um status válido
    success = manager.update_task_status(task.id, "Em Progresso")
    assert success is True
    assert task.status == "Em Progresso"


def test_update_task_invalid_status():
    manager = TaskManager()
    task = manager.create_task("Fazer relatório da TSTI", "Alta")
    
    # Tenta atualizar para um status que não existe
    with pytest.raises(ValueError):
        manager.update_task_status(task.id, "Status Inexistente")


def test_delete_task():
    manager = TaskManager()
    task = manager.create_task("Tarefa temporária")
    
    assert len(manager.list_tasks()) == 1
    success = manager.delete_task(task.id)
    
    assert success is True
    assert len(manager.list_tasks()) == 0