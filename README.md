<div align="center">

<img src="docs/img/banner.png" alt="Fatum Betula - Tradução PT-BR (Português do Brasil)" width="100%">

# Fatum Betula — Tradução PT-BR

**Tradução completa de *Fatum Betula* para o Português do Brasil.**
Falas, inspeções, finais, créditos, menus e até as imagens com texto, sem precisar de nenhum mod.

[![Baixar](https://img.shields.io/badge/⬇_BAIXAR_A_TRADUÇÃO-v1.0.0-1a1816?style=for-the-badge)](https://github.com/devricardorodrigues/fatum-betula-ptbr/releases/latest)
[![Steam](https://img.shields.io/badge/Jogo_original-Steam-1b2838?style=for-the-badge&logo=steam)](https://store.steampowered.com/app/1281270/Fatum_Betula/)
[![Site](https://img.shields.io/badge/Página_do_projeto-e48d85?style=for-the-badge)](https://devricardorodrigues.github.io/fatum-betula-ptbr/)

<sub>🟥🟩🟪 &nbsp; *Fatum Betula, Bétula do Destino.* &nbsp; 🟪🟩🟥</sub>

</div>

---

## 🌳 Sobre

[**Fatum Betula**](https://store.steampowered.com/app/1281270/Fatum_Betula/) é um jogo de exploração surreal com estética de PS1, criado por **Bryce Bucher**. Esta é uma tradução **não oficial**, feita por fãs, para quem quer jogar em português.

- ✍️ **Tradução feita à mão**, frase por frase, sem tradutor automático (357 frases).
- 🖼️ **Imagens com texto redesenhadas** com as mesmas fontes, cores e sombras do original: título, aviso de epilepsia, opções, pausa, salvar/carregar e tela de carregamento.
- 🧩 **Sem mods:** não usa BepInEx nem AutoTranslator. A tradução vai direto nos arquivos do jogo, com backup automático.
- 🛡️ **Não mexe na lógica:** combinações de líquidos, finais e saves continuam funcionando igual. O texto só é traduzido na hora de aparecer na tela.
- ↩️ **Desinstala com um clique** e devolve o jogo exatamente ao original.

## 📸 Como fica

<div align="center">

**A primeira frase do jogo**

<img src="docs/img/primeira-frase.png" alt="Primeira frase de Fatum Betula em português: Dizem que o próprio ar tem um rosto." width="85%">

| Tela de título | Opções |
|:---:|:---:|
| <img src="docs/img/tela-titulo.png" alt="Tela de título de Fatum Betula em português"> | <img src="docs/img/opcoes.png" alt="Menu de opções de Fatum Betula em português"> |
| **Pausa / inventário** | **Salvar e carregar** |
| <img src="docs/img/pausa.png" alt="Menu de pausa em português"> | <img src="docs/img/salvar.png" alt="Tela de salvar em português"> |

### Antes e depois

<img src="docs/img/antes-depois-titulo.png" alt="Tela de título: original em inglês e traduzida" width="100%">
<img src="docs/img/antes-depois-opcoes.png" alt="Opções: original em inglês e traduzida" width="100%">
<img src="docs/img/antes-depois-aviso.png" alt="Aviso de epilepsia: original em inglês e traduzido" width="100%">
<img src="docs/img/antes-depois-pausa.png" alt="Menu de pausa: original em inglês e traduzido" width="100%">

</div>

## ⬇️ Como instalar

1. **Feche o jogo.**
2. Baixe o arquivo **`Fatum-Betula-PTBR-v1.0.0.zip`** na página de [**Releases**](https://github.com/devricardorodrigues/fatum-betula-ptbr/releases/latest).
3. Extraia o zip em qualquer pasta.
4. Dê dois cliques em **`Instalar.bat`**.
   - O instalador acha o jogo da Steam sozinho. Se não achar, ele pede a pasta (a que tem o `Fatum Betula.exe`).
   - Se o Windows mostrar *"O Windows protegeu o computador"*, clique em **Mais informações** → **Executar assim mesmo**. O aviso aparece só porque o instalador não tem assinatura digital paga, e o código dele está todo aqui no repositório.
5. Abra o jogo normalmente pela Steam. Pronto! 🎉

> Se a Steam perguntar qual versão abrir, escolha **"Jogar Fatum Betula"** (a versão padrão em inglês).

### Como desinstalar

- Dê dois cliques em **`Desinstalar.bat`**. O jogo volta exatamente ao original. **Ou:**
- Na Steam: botão direito no jogo → **Propriedades** → **Arquivos instalados** → **Verificar integridade dos arquivos**.

## 🎮 Versão do jogo

| | |
|---|---|
| **Versão testada** | Steam, build **17419841** (versão padrão em inglês, `Fatum Betula.exe`) |
| **Sistema** | Windows 10/11 (usa o .NET Framework 4.8, que já vem no Windows) |
| **Seus saves** | Continuam funcionando, com ou sem a tradução |

Antes de alterar qualquer coisa, o instalador confere se o seu jogo é **exatamente** essa versão. Se o jogo tiver sido atualizado, ele avisa e **não mexe em nada**.

### 🔄 O jogo atualizou e a tradução parou de instalar?

Vou tentar manter o projeto atualizado conforme o jogo for recebendo atualizações. Se encontrar algum problema de versão desatualizada, [abra uma issue](https://github.com/devricardorodrigues/fatum-betula-ptbr/issues) dizendo o número da build (Steam → Propriedades do jogo → Atualizações).

Enquanto isso, **qualquer pessoa pode atualizar a tradução**: todos os arquivos do projeto estão aqui, e dá para fazer isso com a ajuda de uma inteligência artificial como o **[Claude Code](https://claude.com/claude-code)**. O passo a passo, incluindo um texto pronto para colar na IA, está em **[COMO-ATUALIZAR.md](COMO-ATUALIZAR.md)**.

## 🛠️ Como funciona (para curiosos e desenvolvedores)

O jogo é feito em Unity 2019 (Mono). O instalador:

1. Confere a versão (SHA-256) de cada arquivo e faz **backup** em `Fatum Betula_Data\PTBR_backup`.
2. Adiciona a biblioteca **`FatumBetula.PTBR.dll`**, que guarda a tabela de tradução.
3. Edita o `Assembly-CSharp.dll` (com [dnlib](https://github.com/0xd4d/dnlib)) para que todo texto passe por `PTBR.T()` **na hora de ir para a tela**. Os dados internos continuam em inglês, então nada da lógica quebra.
4. Grava as imagens traduzidas no lugar das originais (mesmo tamanho e formato: DXT1, DXT5, RGB24 e ARGB4444).

```
fatum-betula-ptbr/
├── src/biblioteca/       Biblioteca de tradução (C#) + gerador a partir da tabela
├── src/instalador/       Instalador/desinstalador (C#, .NET Framework 4.8)
├── ferramentas/          Scripts Python: tabela de tradução (tr.py), extração e
│                         recriação das imagens (retext.py, specs.py, build.py...)
├── imagens-traduzidas/   Imagens traduzidas em PNG
├── pacote/               Arquivos que vão no zip (manifesto, imagens, LEIA-ME)
├── docs/                 Página do projeto (GitHub Pages) e imagens
└── compilar.ps1          Gera o zip de instalação em dist/
```

**Corrigir ou melhorar uma frase:** edite `ferramentas/tr.py` (cada linha é `('original em inglês', 'tradução')`), rode `.\compilar.ps1` e instale o zip gerado em `dist\`. Pull requests são muito bem-vindos!

## 💛 Agradecimentos

Um agradecimento enorme ao **Bryce Bucher**, criador de *Fatum Betula*, pelo ótimo trabalho. É um jogo único, estranho e lindo, com uma atmosfera que fica na cabeça muito depois de terminar. Esta tradução existe porque o jogo merece ser jogado por mais gente.

👉 **Se você ainda não tem o jogo, compre na [Steam](https://store.steampowered.com/app/1281270/Fatum_Betula/) e apoie o desenvolvedor.**

Também agradeço:
- à trilha de **Simone Peltier** e a todos que aparecem nos créditos do jogo;
- ao [dnlib](https://github.com/0xd4d/dnlib) (MIT), usado pelo instalador;
- ao [UnityPy](https://github.com/K0lb3/UnityPy), usado nas ferramentas de imagem.

Tradução e ferramentas feitas com a ajuda do Claude Code (Anthropic).

## ⚖️ Aviso legal

Projeto de fãs, **não oficial** e sem fins lucrativos, sem ligação com o desenvolvedor. *Fatum Betula* e todos os seus elementos pertencem ao autor. Este repositório **não contém os arquivos do jogo**, só a tradução e as ferramentas, e só funciona para quem tem o jogo. Se o autor pedir, o projeto será retirado do ar.

O código deste repositório está sob a [licença MIT](LICENSE).

---

<sub>**Palavras-chave:** Fatum Betula tradução, Fatum Betula PT-BR, Fatum Betula português, Fatum Betula em português, Fatum Betula legendado, tradução Fatum Betula Steam, patch de tradução, Fatum Betula Portuguese translation, Fatum Betula Brazilian Portuguese, Fatum Betula Portuguese mod, Fatum Betula PTBR patch, Fatum Betula translation mod, Bryce Bucher, Bétula do Destino.</sub>
