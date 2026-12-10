# AI Skills 2027

[![AI Skills 2027: practice and prove the results](guia/assets/capa/capa.png)](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Video: [in the guide](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/en/#video) (in Portuguese; the YouTube version will be added once it is published)

## What it is

**You want to know whether AI really helps you at work.** AI Skills 2027 is a free lab for anyone who has tried an AI chat tool and wants to use the results at work. You practice by preparing a proposal after a meeting. The exercise takes you through the review and shows you how to measure the time. Open this page in your browser to get started. The lab includes the following:

- **the ten skills**: what to practice, what evidence to keep, and a way to track your progress
- **the proposal case study**: three simulated scenarios and a calculator that includes review time
- **the kit**: a pilot worksheet and three test cases you can apply to your own task

In 2027, as AI models take on more steps in a task, writing the prompt is just the start. Checking results, limiting what AI can do, and measuring the work become part of your routine.

## 📖 User guide

Full guide (landing page + step by step, nothing technical): **https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/en/**

Choose a task that often needs rework, identify the skill you need to practice, and try out a process others can verify. The guide includes ten exercises, three simulated scenarios, and a calculator that accounts for review time. The kit’s Markdown and CSV files use fictional examples in Portuguese.

## Get started

Copy the prompt, replace the fields in brackets, and paste it into the AI chat tool approved for the task’s data:

```text
Draft a [deliverable] for [audience]. The goal is [outcome]. Use only [approved documents or data]. A good result must meet [criteria someone can verify]. Avoid [mistakes that cause rework]. If essential information is missing, say what you need. At the end, show where each important piece of information came from and what needs human review.
```

---

## Technical installation

There is nothing to install to use the lab: the guide is a static page and progress is stored in the browser’s `localStorage`.

### Files

| Path | What it is |
|---|---|
| `guia/index.html`, `guia/en/`, `guia/es/` | published pages (generated; do not edit by hand) |
| `guia/assets/` | banners per language, hero photo and profile photos |
| `guia/videos/` | 16:9 and 9:16 project videos, with posters |
| `conteudo/pagina.html` | guide template (CSS, ARCKHÉ AI v2 skeleton and JavaScript) |
| `conteudo/pt.json`, `en.json`, `es.json` | all guide text, with the same keys in the three languages |
| `gerar.py` | merges template and text and writes the three pages |
| `kit/piloto.md` | pilot worksheet (brief and results table, in Portuguese) |
| `kit/casos.csv` | three test cases: normal, missing price and exception (in Portuguese) |
| `PLAYBOOK.md` | from an empty folder to the pilot, with a flow diagram (in Portuguese) |

### Edit the guide

Change `conteudo/*.json` or `conteudo/pagina.html` and run:

```bash
python3 gerar.py
```

`gerar.py` uses Python 3 and the standard library. It refuses to build if a language has different keys or list sizes than the Portuguese file. The videos in `guia/videos/` are added to the `#video` section automatically when the file exists.

## The process, start to finish

1. 🧠 Open the [guide](https://linnoff88-dev.github.io/arckhe-habilidades-ia-2027/guia/en/) in your browser. Mark the skills you can already demonstrate and choose the first exercise you haven’t completed. Your browser saves your progress.
2. 🧠 Open the [pilot template](kit/piloto.md) (in Portuguese). Choose a recurring task and write the brief.
3. 🧠 Run through the [three test cases](kit/casos.csv). Compare the actual results with the expected results and time the review.
4. 🧠 Follow the [playbook](PLAYBOOK.md) (in Portuguese) and show the before-and-after results to the people who use the deliverable.
5. ⚙️ To edit the guide, update `conteudo/*.json` or `conteudo/pagina.html` and run `python3 gerar.py` (see [Technical installation](#technical-installation)). The published pages are in `guia/`, `guia/en/`, and `guia/es/`.

## Practice roadmap

- **Direct.** Try it on one task and write a request whose result you can verify.
- **Verify.** Gather cases with expected results and turn corrections into criteria.
- **Operate.** Break the work into stages, define what’s allowed, and show the result with evidence.

## Self-learning

Try one change per round. Save the version of the brief and the results of every case, including those that got worse.

## Lessons

Human review counts toward the total time. A quick draft that needs rework can take longer than the previous process.
