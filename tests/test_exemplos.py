"""Executa todos os exemplos do curso e falha se algum terminar com erro.

Rodar na raiz do repositório:  python -m unittest discover -s tests -v
"""
import os
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CURSO = RAIZ / "formacao_python_fundamentals"

# Respostas digitadas para os exemplos que usam input(), uma por linha.
ENTRADAS = {
    "modulo_1/01_conhecendo_a_linguagem/funcoes_entrada_saida.py": "Márcio\n23\n",
    "modulo_1/01_conhecendo_a_linguagem/modo_interativo.py": "quit\n",
    "modulo_1/03_condicionais_e_repeticao/condicionais/if_elif_else.py": "1500\n2500\n1\n100\n",
    "modulo_1/03_condicionais_e_repeticao/repeticao/sem_repeticao.py": "5\n",
    "modulo_1/03_condicionais_e_repeticao/repeticao/laco_for.py": "Estudando Python\n",
    "modulo_1/03_condicionais_e_repeticao/repeticao/laco_for_else.py": "Estudando Python\n",
    "modulo_1/03_condicionais_e_repeticao/repeticao/laco_while.py": "1\n2\n0\n",
    "modulo_1/03_condicionais_e_repeticao/repeticao/laco_while_else.py": "1\n2\n0\n",
}


def exemplos():
    return sorted(CURSO.rglob("*.py"))


class TodosOsExemplosRodam(unittest.TestCase):
    def test_existem_exemplos(self):
        self.assertGreater(len(exemplos()), 0)

    def test_cada_exemplo_roda_sem_erro(self):
        ambiente = dict(os.environ, PYTHONIOENCODING="utf-8")
        for arquivo in exemplos():
            relativo = arquivo.relative_to(CURSO).as_posix()
            with self.subTest(exemplo=relativo):
                resultado = subprocess.run(
                    [sys.executable, str(arquivo)],
                    input=ENTRADAS.get(relativo, ""),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    timeout=20,
                    env=ambiente,
                )
                self.assertEqual(
                    resultado.returncode, 0,
                    f"{relativo} terminou com erro:\n{resultado.stderr[-800:]}",
                )


if __name__ == "__main__":
    unittest.main()
