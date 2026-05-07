"""Testes unitários para o módulo app."""

import os
import sys
import json
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import app


class TestTodoApp(unittest.TestCase):
    """Testes para as funções do To-Do List."""

    def setUp(self):
        """Cria arquivo temporário para os testes."""
        self.tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        )
        self.tmp.write("[]")
        self.tmp.close()
        self._original = app.TASKS_FILE
        app.TASKS_FILE = self.tmp.name

    def tearDown(self):
        """Remove arquivo temporário."""
        app.TASKS_FILE = self._original
        os.unlink(self.tmp.name)

    def test_add_task(self):
        task = app.add_task("Estudar GCS", "Capítulo 3")
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Estudar GCS")
        self.assertFalse(task["done"])

    def test_list_tasks(self):
        app.add_task("Tarefa 1")
        app.add_task("Tarefa 2")
        tasks = app.list_tasks()
        self.assertEqual(len(tasks), 2)

    def test_complete_task(self):
        app.add_task("Tarefa teste")
        result = app.complete_task(1)
        self.assertTrue(result)
        tasks = app.list_tasks()
        self.assertTrue(tasks[0]["done"])

    def test_remove_task(self):
        app.add_task("Tarefa para remover")
        result = app.remove_task(1)
        self.assertTrue(result)
        self.assertEqual(len(app.list_tasks()), 0)

    def test_complete_nonexistent(self):
        self.assertFalse(app.complete_task(999))

    def test_remove_nonexistent(self):
        self.assertFalse(app.remove_task(999))


if __name__ == "__main__":
    unittest.main()
