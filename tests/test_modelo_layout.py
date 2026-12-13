"""Testes matemáticos isolados, sem executar o otimizador ou abrir gráficos."""
import ast
import unittest
from pathlib import Path

import numpy as np


def carregar_funcoes():
    source = Path(__file__).resolve().parents[1] / "layout-inteligente.py"
    arvore = ast.parse(source.read_text(encoding="utf-8-sig"))
    nomes = {"flow_distance", "total_distance", "calculate_total_time", "cost_function"}
    funcoes = [n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name in nomes]
    assert len(funcoes) == len(nomes)
    scope = {"np": np, "process_time_per_machine": 5, "time_per_meter": 1,
             "minimum_distance": 2, "factory_length": 50, "factory_width": 30}
    exec(compile(ast.Module(body=funcoes, type_ignores=[]), str(source), "exec"), scope)
    return scope


class TestModeloLayout(unittest.TestCase):
    def test_distancia_saida_entrada_e_tempo(self):
        f = carregar_funcoes()
        maquinas = {"A": (0, 0, 10, 4), "B": (12, 0, 2, 4)}
        self.assertAlmostEqual(f["total_distance"](maquinas), 2)
        self.assertAlmostEqual(f["calculate_total_time"](maquinas), 12)
        self.assertAlmostEqual(f["cost_function"](maquinas), 2)

    def test_penalidade_considera_dimensoes_diferentes(self):
        f = carregar_funcoes()
        maquinas = {"A": (0, 0, 10, 4), "B": (11, 0, 2, 4)}
        self.assertGreater(f["cost_function"](maquinas), f["total_distance"](maquinas))

    def test_sem_deslocamento(self):
        f = carregar_funcoes()
        self.assertEqual(f["flow_distance"]((0, 0, 10, 4), (10, 0, 2, 4)), 0)
        self.assertEqual(f["total_distance"]({}), 0)


if __name__ == "__main__":
    unittest.main()
