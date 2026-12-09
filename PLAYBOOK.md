# Playbook de implementação

Use uma tarefa recorrente e uma amostra pequena. O objetivo do primeiro piloto é observar a entrega de ponta a ponta e poder explicar cada decisão.

## Da pasta vazia ao piloto

1. Crie uma pasta para o piloto. Copie [o modelo de trabalho](kit/piloto.md) para `piloto.md`. Nomeie a entrega, a pessoa que a recebe e a pessoa que aprova.
2. Use três casos da [planilha de teste](kit/casos.csv) para ensaiar. Depois substitua por exemplos do seu processo identificados com códigos em vez de nomes de clientes. Guarde os resultados em `resultados.csv`.
3. Faça a tarefa à mão e anote o tempo total em cada caso. A medição começa quando os insumos chegam e termina depois da conferência.
4. Use o [modelo de briefing](kit/piloto.md#briefing) para produzir rascunhos num chat autorizado para os dados da tarefa. Compare o que saiu com a coluna `esperado` e anote também o tempo de revisão.
5. Desenhe o fluxo com o responsável pela entrega. Separe consultas e regras fixas do trabalho de redação. Mantenha credenciais de envio e publicação fora do espaço de rascunhos.
6. Repita os três casos a cada mudança relevante. Se um caso regredir, volte à versão anterior do briefing ou procedimento e corrija uma regra por vez.
7. Preencha a [ficha de resultado](kit/piloto.md#resultado) e apresente um par de exemplos, incluindo a exceção, para a pessoa que usa o trabalho.

```mermaid
flowchart LR
    A[Registrar pedido] --> B{Campos e preço completos?}
    B -- Não --> C[Registrar pendência]
    B -- Sim --> D{Exceção comercial?}
    D -- Sim --> E[Decisão da responsável]
    D -- Não --> F[Rascunhar proposta]
    F --> G[Revisão e aprovação]
    G --> H[Entrega pela responsável]
```

## Quando repetir

Agende a conferência depois de cada alteração de instruções, dados ou ferramentas. A responsável pelo processo verifica pendências e erros antes de aumentar o lote. Guarde data, versão, caso, decisão, motivo e responsável. Registre apenas os identificadores e dados necessários à revisão.

## Pronto quando

O caso normal chega à revisão, a ausência de preço interrompe o fluxo e o desconto excepcional só avança com decisão humana. O tempo assistido inclui revisão. A ficha informa quantos casos foram observados e quem conferiu.
