# mzm-runtime-agents

## Função deste consumidor

Catálogo de conformidade para os stubs C# 151–180; verifica numeração, namespaces e metadados de scaffold, sem atribuir comportamento de agente aos stubs.

## Validação local

Este repositório possui validações próprias em `tests/`, voltadas a: Validação de inventário e consistência entre nome de arquivo, classe, namespace, seção e número.

Execute `python -m unittest discover -s tests -v`. Para o orquestrador WSL instale antes `requirements-test.txt`; para o adaptador HTTP instale `requirements.txt`. Os testes unitários não acessam serviços externos.

## Proveniência e grafo

O snapshot de origem está em `upstream/mzm-windows-sdk/runtime/agents/`, copiado de `https://github.com/alexandrepedrosaai/Windows-AGI-Mesh/tree/6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a/mzm-windows-sdk/runtime/agents` no commit `6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a`. A licença/aviso de origem foi preservado em `LICENSE.md`

A cópia é um snapshot versionado, não uma dependência GitHub demonstrada. **Este repositório ainda não declara uma aresta de dependência para `alexandrepedrosaai/Windows-AGI-Mesh`**: os workflows reutilizáveis únicos precisam ser adicionados e validados na origem e chamados aqui por SHA completo; nenhum caminho de workflow inexistente foi referenciado.

## Limites conhecidos

O conteúdo e o teste validam somente o escopo descrito acima. Não implicam agente autônomo pronto para produção, execução quântica/fotônica real, ou disponibilidade de serviços externos. Consulte `SOURCE.md` para o status específico.
