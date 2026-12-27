# Revisão às cegas e pedido de decisão

Vale para qualquer IA ou pessoa, em todos os repositórios. Em piloto de 26/12/2026 a 09/01/2027 (o Abel escolheu "Começar o piloto" em 26/12/2026). A conta é feita sobre os 5 primeiros PRs revisados, somando todos os repositórios. Em 09/01 o Abel decide se a regra fica, muda ou sai, mesmo que os 5 não tenham sido alcançados. Se a revisão não achar nenhum erro real, a recomendação é tirar.

Ideias adaptadas do manual Fabrica, da DeskLabs (licença MIT, commit 827e53c, https://github.com/DeskLabs-OpenSource/Fabrica), escritas com as nossas palavras.

## Revisão às cegas de um PR

1. Quem revisa não escreveu a mudança. Quando for uma IA, é uma sessão nova, sem a conversa em que a mudança foi feita.
2. Quem revisa recebe o pedido original, o diff e os arquivos do repositório. Não recebe a conclusão de quem escreveu, nem frases como "está tudo certo" ou "os testes passaram".
3. Quem revisa roda o que afirma. Cada achado tem arquivo e linha, o que acontece de errado e como reproduzir. Suspeita sem prova é escrita como suspeita.
4. Quem escreveu confere cada achado antes de corrigir, e responde: corrigido, não procede (com a prova) ou fica para depois (com o motivo).
5. O resultado fica no próprio PR, na seção "Revisão às cegas" da descrição.

O registro tem sempre estas partes:

- **Pedido e versão revisados:** o que foi pedido e o commit.
- **O que foi rodado:** comandos e resultado.
- **Achados:** lista com a resposta de cada um, ou "nenhum".
- **Não medido:** o que ninguém testou. É obrigatório. Se tudo foi testado, escrever o que garante isso.

A revisão não substitui o OK do Abel, e o merge continua sendo dele. Para vídeo, valem também os juízes cegos do RH-08 e a RH-10.

## Pedido de decisão ao Abel

Antes de pedir, conferir se ele já decidiu. Cada pedido traz:

- a pergunta em uma frase, sem termo técnico;
- a opção recomendada e o motivo;
- o que acontece com cada opção;
- para o que dá para desfazer: o que será feito se não houver resposta, e a partir de que dia.

O padrão por falta de resposta só vale para o que dá para desfazer: continuar um rascunho, escolher um nome, adiar. Gasto, geração paga, publicação, merge, fechar PR, apagar arquivo e mudança em produção não têm padrão nem prazo: esperam o sim dele, e o pedido diz isso.
