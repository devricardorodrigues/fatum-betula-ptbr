# Recompila a biblioteca e o instalador e monta o pacote em dist\.
# Requisitos: .NET SDK 8+, Python 3, jogo instalado (ou -GameManaged "<pasta>\Fatum Betula_Data\Managed").
param([string]$GameManaged = "")
$ErrorActionPreference = "Stop"
$R = $PSScriptRoot; $V = (Get-Content "$R\VERSION").Trim()
$out = "$R\dist\Fatum Betula PT-BR"
Remove-Item "$R\dist" -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force "$out\dados\imagens" | Out-Null
python "$R\src\biblioteca\gen_helper.py"
$gm = @(); if ($GameManaged) { $gm = @("-p:GameManaged=$GameManaged") }
dotnet build "$R\src\biblioteca\FatumBetula.PTBR.csproj" -c Release -o "$R\dist\_bib" @gm
dotnet build "$R\src\instalador\Patcher.csproj" -c Release -o "$R\dist\_inst"
Copy-Item "$R\dist\_inst\InstalarTraducao.exe", "$R\dist\_inst\InstalarTraducao.exe.config", "$R\dist\_inst\dnlib.dll" $out
Copy-Item "$R\dist\_bib\FatumBetula.PTBR.dll", "$R\pacote\manifest.txt", "$R\pacote\assembly_sha.txt" "$out\dados"
Copy-Item "$R\pacote\imagens\*.bin" "$out\dados\imagens"
Copy-Item "$R\pacote\LEIA-ME.txt", "$R\pacote\Instalar.bat", "$R\pacote\Desinstalar.bat", "$R\pacote\LICENSE-dnlib.txt" $out
Remove-Item "$R\dist\_bib", "$R\dist\_inst", "$R\src\biblioteca\PTBR.cs" -Recurse -Force
Compress-Archive -Path $out -DestinationPath "$R\dist\Fatum-Betula-PTBR-v$V.zip" -Force
Write-Host "Pacote pronto: dist\Fatum-Betula-PTBR-v$V.zip"
