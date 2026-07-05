# Roteiro do projeto

O produto final será um gerenciador de tarefas executado no terminal. Cada etapa
acrescenta uma capacidade visível e introduz poucos conceitos novos.

## Etapa 1 — Primeiro programa

**Resultado:** executar `python3 app.py` e ver o nome do aplicativo.

Conceitos: arquivo Python, `print`, strings, execução e mensagens de erro.

Critério de conclusão: o estudante consegue explicar a diferença entre o
arquivo do programa, o comando usado para executá-lo e a saída exibida.

## Etapa 2 — Conversar com o usuário

**Resultado:** pedir o nome do usuário e exibir uma saudação personalizada.

Conceitos: `input`, variáveis e interpolação com f-strings.

Critério de conclusão: o estudante consegue explicar onde o valor digitado é
guardado e quando ele deixa de existir.

## Etapa 3 — Um menu com decisões

**Resultado:** mostrar opções como listar, adicionar e sair; executar uma
resposta diferente para cada escolha.

Conceitos: `if`, `elif`, `else`, comparação e indentação.

Nesta etapa, cada opção pode apenas exibir uma mensagem provisória.

## Etapa 4 — Manter o programa aberto

**Resultado:** repetir o menu até o usuário escolher sair.

Conceitos: `while`, condição de parada e fluxo de execução.

Inclua uma resposta segura para opções desconhecidas.

## Etapa 5 — Guardar e listar tarefas

**Resultado:** adicionar descrições a uma lista e numerá-las ao listar.

Conceitos: listas, `append`, `len` e `for`.

Comece com uma lista vazia. Trate explicitamente o caso em que não há tarefas.

## Etapa 6 — Organizar com funções

**Resultado:** o programa mantém o mesmo comportamento, mas cada operação tem
uma função com responsabilidade clara.

Conceitos: definição e chamada de função, parâmetros, retorno e escopo.

Faça a reorganização em pequenos passos, executando o programa após cada função
extraída.

## Etapa 7 — Estado da tarefa

**Resultado:** cada tarefa tem descrição e indicação de concluída; o usuário
pode concluir uma tarefa pelo número.

Conceitos: dicionários, booleanos, acesso e alteração de valores.

Valide números inexistentes e entradas que não sejam números sem encerrar o
programa inesperadamente.

## Etapa 8 — Salvar entre execuções

**Resultado:** tarefas continuam disponíveis depois de fechar e abrir o app.

Conceitos: arquivos, módulo `json`, leitura, escrita e arquivo inexistente.

Use um arquivo `tarefas.json`. Não apague dados válidos ao encontrar uma entrada
inválida; primeiro entenda e comunique o erro.

## Etapa 9 — Verificar automaticamente

**Resultado:** funções centrais podem ser verificadas sem navegar manualmente
pelo menu.

Conceitos: comportamento esperado, casos de teste e regressão. Use `unittest`,
que já faz parte do Python.

Comece por funções que não chamam `input` diretamente. Teste ao menos um caso
normal e um caso de erro ou limite.

## Etapa 10 — Revisar e publicar

**Resultado:** outra pessoa consegue baixar, entender e executar o projeto.

Conceitos: documentação, revisão, nomes claros e histórico Git.

Atualize este README com uma descrição real do app, exemplos de uso e decisões
tomadas. Remova instruções que já não descrevam o estado final, preservando o
histórico de aprendizado em um documento separado.

## Extensões opcionais

Somente depois das etapas principais:

- remover ou editar uma tarefa;
- filtrar tarefas pendentes e concluídas;
- incluir prioridade ou prazo;
- separar o código em módulos;
- adicionar argumentos de linha de comando com `argparse`;
- melhorar os testes.
