# Primeiro App em Python

Este projeto é um percurso prático para quem nunca programou — ou está voltando
depois de muito tempo. Ao final, você terá criado no terminal um gerenciador de
tarefas capaz de adicionar, listar, concluir e salvar tarefas.

O Codex será seu tutor. Ele deve explicar um passo pequeno por vez, pedir que
você escreva o código e ajudar a entender erros. Ele não deve entregar o app
pronto.

## O que você vai aprender

- executar um programa Python no terminal;
- usar textos, números, variáveis e entrada de dados;
- tomar decisões com `if`;
- repetir ações com laços;
- organizar código em funções;
- trabalhar com listas e dicionários;
- salvar dados em um arquivo JSON;
- verificar o comportamento do programa com testes.

## Preparando o computador

Você precisará de um **terminal**, que é o programa no qual digitamos comandos.
No macOS, pressione `Command + Espaço`, digite `Terminal` e pressione `Enter`.

Vamos instalar o Python com o [asdf](https://asdf-vm.com/). O asdf é um
gerenciador de versões: ele permite instalar o Python e escolher qual versão
cada projeto deve usar. Os passos abaixo são necessários apenas uma vez no
computador.

> Estas instruções são destinadas ao macOS e consideram o uso do Zsh, seu shell
> padrão.

### 1. Instale as ferramentas necessárias

O caminho mais simples usa o Homebrew, um instalador de ferramentas de
desenvolvimento para macOS. Confira primeiro se ele já está instalado:

```sh
brew --version
```

Se aparecer `command not found`, instale o Homebrew seguindo as instruções no
[site oficial](https://brew.sh/pt_BR/). Depois, feche e abra o terminal e
execute:

```sh
brew install asdf git coreutils bash openssl readline sqlite3 xz zlib tcl-tk
```

### 2. Configure o asdf no Zsh

O diretório de *shims* contém pequenos arquivos que encaminham comandos como
`python3` para a versão escolhida pelo asdf. Ele precisa estar no `PATH`, a
lista de lugares nos quais o shell procura programas.

Execute:

```sh
echo 'export PATH="${ASDF_DATA_DIR:-$HOME/.asdf}/shims:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

Confirme a instalação:

```sh
asdf version
```

O resultado deve começar com uma versão, por exemplo `v0.18`. O número exato
pode ser diferente.

### 3. Instale o Python 3

O asdf usa **plugins** para aprender a instalar cada linguagem. Adicione o
plugin do Python:

```sh
asdf plugin add python https://github.com/asdf-community/asdf-python.git
```

Agora escolha a versão estável mais recente do Python para este projeto e
instale-a. Execute estes comandos dentro da pasta do projeto:

```sh
asdf set python latest
asdf install
```

A instalação pode levar alguns minutos porque o Python é compilado no seu
computador. O primeiro comando cria o arquivo `.tool-versions`, que informa ao
asdf qual versão deve ser usada nesta pasta.

### 4. Verifique a instalação

Ainda dentro da pasta do projeto, execute:

```sh
python3 --version
asdf current python
```

O primeiro comando deve mostrar `Python 3` seguido do número da versão. O
segundo deve mostrar a mesma versão e indicar o arquivo `.tool-versions` deste
projeto.

Se aparecer `command not found`, feche e abra o terminal e tente novamente. Se
o erro continuar, confira a configuração do arquivo `~/.zshrc` na etapa 2. Se
a instalação do Python falhar, copie desde a primeira linha que contém `error`
até o final da mensagem para investigar a causa.

## Como começar

1. Abra este diretório no terminal.
2. Inicie o Codex neste diretório.
3. Escreva: **“Quero começar a etapa 1.”**
4. Escreva você mesmo cada alteração sugerida.
5. Rode o programa sempre que concluir um passo:

```sh
python3 app.py
```

Se algo der errado, cole a mensagem de erro para o Codex e peça ajuda para
entendê-la. Não peça apenas a resposta: tente explicar antes o que você acha que
aconteceu.

## Percurso

O roteiro completo está em [ROTEIRO.md](ROTEIRO.md). Registre cada avanço em
[PROGRESSO.md](PROGRESSO.md). Para iniciar o percurso com outra pessoa, copie
[PROGRESSO.template.md](PROGRESSO.template.md) e use a cópia como o novo
`PROGRESSO.md`. O arquivo [AGENTS.md](AGENTS.md) define como o Codex deve ensinar
neste repositório.

## Regra principal

O objetivo não é terminar rápido. O objetivo é conseguir explicar o código que
você escreveu. Digitar uma solução pronta não produz essa compreensão.
