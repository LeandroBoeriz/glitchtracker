# GlitchTracker

Aplicação de terminal em Python para gerenciar uma fila local de chamados de TI. Desenvolvida como atividade de Linguagem de Programação no curso de Defesa Cibernética da Fatec Jundiaí.

## Executar

Com Python 3 instalado, execute `python glitchtracker.py` na pasta do projeto. A aplicação usa a biblioteca padrão e grava os chamados em `FilaBugs.txt` no mesmo diretório.

## Fluxo de demonstração

1. Abra um chamado e informe uma data limite.
2. Se quiser demonstrar o alerta, agende-o para alguns minutos à frente e selecione a opção 5. Ela lista alertas programados para a próxima hora quando é acionada.
3. Encerre o programa e execute-o novamente. Consulte a fila pela opção 4 para verificar o registro salvo.
4. Atualize o chamado pela opção 2 e encerre-o pela opção 3. O encerramento remove o chamado da fila.

A aplicação foi projetada para uso local por uma pessoa no terminal.
