# RelatPy — automação de relatórios web

**Python, Playwright e asyncio para executar relatórios com acompanhamento de status.** O projeto nasceu de uma rotina operacional de extração de relatórios. Esta versão pública demonstra a arquitetura em um site fictício local, sem acesso corporativo.

[**Executar o demo**](docs/DEMO.md) · [Código do executor](core/executor.py) · [Documentação](docs/README.md)

![Site fictício local usado pela demonstração RelatPy](docs/assets/relatpy-demo.png)

A imagem é do site de teste, não do sistema corporativo ou do painel Streamlit.

## Experimente em um clone novo

Requer Python 3.12+. Na raiz, crie e ative um ambiente virtual:

```bash
python -m pip install -r requirements-demo.txt
python -m playwright install chromium
python -m demo.run --inicio 2026-11-01 --fim 2026-11-03
```

O comando inicia o site em `127.0.0.1`, seleciona o período e baixa três CSVs em paralelo. Confira `vendas.csv`, `estoque.csv`, `atendimentos.csv`, `status/status.json` e `demo.png` em `demo-output/`. Adicione `--headed` para assistir ao navegador. [Guia por sistema e limites](docs/DEMO.md).

## O que demonstra tecnicamente

| Decisão | Código e evidências |
| --- | --- |
| Limitar concorrência e acompanhar estado por relatório | [Executor](core/executor.py) |
| Associar cada download à aba e ao relatório esperado | [Demo Playwright](demo/run.py), [testes](tests/test_demo.py) |
| Persistir status por arquivo temporário e substituição | [Executor](core/executor.py), [teste de status](tests/test_demo.py) |
| Separar processamento da interface legada | [Worker](worker.py), [painel Streamlit](ui/streamlit_app.py) |
| Reproduzir o cenário local no CI | [Workflow Public demo](.github/workflows/demo.yml) |

## Verificar

```bash
python -m unittest discover -s tests -v
python tools/auditar_publicacao.py
```

Os testes verificam datas, filtro dos CSVs, respostas HTTP e downloads em Chromium. A auditoria de publicação tem outra finalidade: revisar material que não deve ser distribuído.

## Estado e limites

**O demo público funciona por uma entrada independente: `demo.run`.** As entradas legadas `main.py` e Streamlit dependem de configuração e módulos operacionais que não são distribuídos; não são o caminho de avaliação desta amostra.

A demonstração não comprova recuperação de processo interrompido, cancelamento ou economia de tempo em produção. O relato de redução de 30–40 minutos para aproximadamente 4 minutos pertence ao uso operacional informado pelo autor e não é um benchmark público reproduzível.

Próximas melhorias: testar falhas/timeout/cancelamento e medir o cenário fictício com método explícito. [Resumo técnico](README_PORTFOLIO.md) · [Guia legado e sanitização](README_TECHNICAL.md) · [Checklist de publicação](PUBLICATION_CHECKLIST.md)
