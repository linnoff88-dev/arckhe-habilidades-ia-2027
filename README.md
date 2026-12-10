# Habilidades de IA 2027

[![Habilidades de IA 2027: pratique e prove o resultado](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Vídeo: [no guia](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/#video) (a versão no YouTube entra quando for publicada)

## O que é

**Você quer saber se a IA ajuda de verdade no seu trabalho.** Habilidades de IA 2027 é um laboratório gratuito para quem já abriu um chat de IA e quer levar o resultado para o trabalho. Você vai praticar em uma tarefa comum: preparar uma proposta depois de uma reunião. O exercício acompanha a proposta até a revisão e a medição do tempo. Para começar, basta abrir esta página em um navegador. Ele traz:

- **as dez habilidades**: o que praticar e qual evidência guardar, com o seu progresso salvo
- **o caso da proposta**: três situações simuladas e uma calculadora que inclui o tempo de revisão
- **o kit**: uma ficha de piloto e três casos de teste para levar à sua tarefa

Em 2027, à medida que os modelos assumem mais etapas de uma tarefa, escrever o pedido é só o início. Conferir resultados, limitar ações e medir o trabalho se tornam parte da rotina.

## 📖 Guia de uso

Guia completo (landing + passo a passo, sem nada técnico): **https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/**

Escolha uma tarefa que dá retrabalho, descubra qual habilidade precisa treinar e ensaie um processo que outras pessoas conseguem conferir. O guia traz dez práticas, três situações simuladas e uma calculadora que inclui o tempo de revisão. Markdown e CSV do kit usam exemplos fictícios em português.

## Para começar

Copie o pedido, troque os campos entre colchetes e cole no chat de IA liberado para os dados da tarefa:

```text
Prepare um rascunho de [entrega] para [público]. O objetivo é [resultado]. Use somente [documentos ou dados liberados]. Um bom resultado precisa [critérios verificáveis]. Evite [erros que dão retrabalho]. Se faltar um dado indispensável, indique a lacuna. No fim, mostre de onde veio cada dado importante e quais pontos pedem revisão humana.
```

---

## Instalação técnica

Não há nada para instalar para usar o laboratório: o guia é uma página estática e o progresso fica no `localStorage` do navegador.

### Arquivos

| Caminho | O que é |
|---|---|
| `guia/index.html`, `guia/en/`, `guia/es/` | páginas publicadas (geradas; não edite à mão) |
| `guia/assets/` | banners por idioma, foto da hero e fotos dos perfis |
| `guia/videos/` | vídeos 16:9 e 9:16 do projeto, com capas |
| `conteudo/pagina.html` | molde do guia (CSS, esqueleto do padrão ARCKHÉ AI v2 e JavaScript) |
| `conteudo/pt.json`, `en.json`, `es.json` | todo o texto do guia, com as mesmas chaves nos três idiomas |
| `gerar.py` | junta o molde e o texto e grava as três páginas |
| `kit/piloto.md` | ficha de piloto (briefing e tabela de resultado) |
| `kit/casos.csv` | três casos de teste: normal, sem preço e exceção |
| `PLAYBOOK.md` | da pasta vazia ao piloto, com o fluxo em diagrama |

### Editar o guia

Altere `conteudo/*.json` ou `conteudo/pagina.html` e rode:

```bash
python3 gerar.py
```

O `gerar.py` usa Python 3 e a biblioteca padrão. Ele recusa gerar se um idioma tiver chaves ou listas diferentes do PT. Os vídeos de `guia/videos/` entram sozinhos na seção `#video` quando o arquivo existe.

## O processo, do início ao fim

1. 🧠 Abra o [guia](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/) no navegador. Marque o que já consegue demonstrar e escolha a primeira prática pendente. O progresso é salvo no próprio navegador.
2. 🧠 Abra o [modelo de piloto](kit/piloto.md). Escolha uma tarefa recorrente e escreva o briefing.
3. 🧠 Ensaie com os [três casos de teste](kit/casos.csv). Compare o observado com o esperado e cronometre a revisão.
4. 🧠 Siga o [playbook](PLAYBOOK.md) e leve o antes/depois a quem usa a entrega.
5. ⚙️ Para editar o guia, altere `conteudo/*.json` ou `conteudo/pagina.html` e rode `python3 gerar.py` (ver [Instalação técnica](#instalação-técnica)). As páginas publicadas estão em `guia/`, `guia/en/` e `guia/es/`.

## Roadmap de prática

- **Dirigir.** Experimente em uma tarefa e escreva um pedido verificável.
- **Conferir.** Reúna casos com resultado esperado e transforme correções em critérios.
- **Operar.** Separe o trabalho em etapas, delimite permissões e mostre o resultado com evidências.

## Self-learning

Experimente uma mudança por rodada. Guarde a versão do briefing e os resultados de todos os casos, inclusive os que pioraram.

## Lessons

Uma revisão humana faz parte do tempo total. Um rascunho rápido com retrabalho pode custar mais tempo do que o processo anterior.
