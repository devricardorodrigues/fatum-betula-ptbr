# 🔄 Como atualizar a tradução para uma versão nova do jogo

O instalador só funciona na versão exata do jogo que foi traduzida (Steam build **17419841**). Isso é proposital: se o jogo mudar, ele recusa em vez de estragar os arquivos.

Quando o jogo atualiza, normalmente basta refazer **três coisas**:

| O que mudou | O que fazer |
|---|---|
| `Assembly-CSharp.dll` (código do jogo) | Atualizar `pacote/assembly_sha.txt` com o novo SHA-256. Se surgiram falas novas, adicioná-las em `ferramentas/tr.py`. |
| Posição das imagens nos `.resS` | Regenerar `pacote/manifest.txt` e `pacote/imagens/*.bin` com `ferramentas/mkpatch.py`. |
| Imagens com texto redesenhadas pelo autor | Ajustar `ferramentas/specs.py` e recriar com `ferramentas/build.py`. |

## Fazendo com uma IA (recomendado)

Você não precisa saber programar. Use uma IA que mexe em arquivos no seu computador, como o **[Claude Code](https://claude.com/claude-code)**:

1. Baixe este repositório (botão verde **Code → Download ZIP**) e extraia.
2. **Desinstale a tradução antiga**, ou use "Verificar integridade dos arquivos" na Steam, para o jogo ficar 100% original.
3. Abra o Claude Code na pasta do repositório e cole o texto abaixo:

```text
Este repositório é a tradução PT-BR do jogo Fatum Betula (Unity 2019, Mono), que é
aplicada sem mods: um instalador em C# (src/instalador) injeta chamadas a
FatumBetula.PTBR.dll (src/biblioteca) antes de cada UnityEngine.UI.Text.set_text no
Assembly-CSharp.dll e grava imagens traduzidas em offsets fixos dos arquivos .resS.
O jogo foi atualizado e o instalador recusa a versão nova. Leia README.md e
COMO-ATUALIZAR.md e atualize o projeto para a versão instalada em
"<COLE AQUI A PASTA DO JOGO>":
1. Recalcule pacote/assembly_sha.txt com o Assembly-CSharp.dll original novo.
2. Extraia os textos novos/alterados do jogo e atualize ferramentas/tr.py, mantendo
   o estilo e as quebras de linha da tradução existente.
3. Regenere pacote/manifest.txt e pacote/imagens/*.bin com ferramentas/mkpatch.py
   (confira formato, tamanho e orientação de cada textura).
4. Rode compilar.ps1, instale o zip de dist/ e teste no jogo: título, opções,
   carta inicial passando todas as páginas, salvar/carregar e o desinstalador.
Não traduza strings usadas pela lógica (nomes de líquidos, finais, cenas).
```

4. Teste no jogo e, se der tudo certo, **mande um pull request** ou abra uma issue com os arquivos. Assim todo mundo recebe a atualização. 💛

## Fazendo na mão

Requisitos: Windows, [.NET SDK 8](https://dotnet.microsoft.com/download), Python 3 com `pip install UnityPy Pillow opencv-python-headless numpy`.

```powershell
# 1) Hash do código original
(Get-FileHash "<jogo>\Fatum Betula_Data\Managed\Assembly-CSharp.dll" -Algorithm SHA256).Hash.ToLower() > pacote\assembly_sha.txt

# 2) Imagens: gera os .bin e um manifest.json (converta para pacote\manifest.txt:
#    nome|arquivo|offset|tamanho|sha_original|sha_novo)
python ferramentas\mkpatch.py <pasta-de-trabalho> "<jogo>\Fatum Betula_Data"

# 3) Compila e gera o zip
.\compilar.ps1
```

Os scripts em `ferramentas/` foram escritos para uso interno e esperam uma pasta de trabalho com `tex/` (texturas originais exportadas por `dumptex.py`) e `newtex/` (as PNG de `imagens-traduzidas/`). Leia o começo de cada script antes de rodar.
