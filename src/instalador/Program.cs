using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
using dnlib.DotNet;
using dnlib.DotNet.Emit;

// Instalador da tradução PT-BR de Fatum Betula.
// Uso: InstalarTraducao.exe [instalar|desinstalar] [pasta do jogo]
static class Program
{
    const string AsmName = "Assembly-CSharp.dll";
    const string HelperName = "FatumBetula.PTBR.dll";
    const string BackupDir = "PTBR_backup";

    // Prefixo \?\ libera caminhos com mais de 260 caracteres (pastas muito fundas).
    static string Here => LongPath(AppDomain.CurrentDomain.BaseDirectory);
    static string LongPath(string p) => p.StartsWith(@"\\") ? p : @"\\?\" + Path.GetFullPath(p);

    static int Main(string[] args)
    {
        Console.OutputEncoding = Encoding.UTF8;
        Console.WriteLine("=== Fatum Betula - Tradução PT-BR ===\n");
        try
        {
            string mode = args.Length > 0 ? args[0].ToLowerInvariant() : "instalar";
            string game = args.Length > 1 ? args[1] : FindGame();
            if (game == null) { Fail("Não achei o jogo. Rode de novo informando a pasta: InstalarTraducao.exe instalar \"C:\\...\\Fatum Betula\""); return 1; }
            string data = FindData(game);
            if (data != null) data = LongPath(data);
            if (data == null) { Fail("Pasta do jogo inválida (não achei 'Fatum Betula_Data'): " + game); return 1; }
            Console.WriteLine("Jogo: " + Path.GetDirectoryName(data).Replace(@"\\?\", "") + "\n");
            if (mode.StartsWith("des") || mode == "uninstall") Uninstall(data); else Install(data);
            return 0;
        }
        catch (Exception e) { Fail(e.Message); return 1; }
        finally { if (!Console.IsInputRedirected) { Console.WriteLine("\nPressione Enter para fechar."); Console.ReadLine(); } }
    }

    static void Fail(string m) { Console.ForegroundColor = ConsoleColor.Red; Console.WriteLine("ERRO: " + m); Console.ResetColor(); }

    static string FindData(string dir)
    {
        foreach (var c in new[] { dir, Path.Combine(dir, "Fatum Betula") })
        {
            var d = Path.Combine(c, "Fatum Betula_Data");
            if (Directory.Exists(d) && File.Exists(Path.Combine(d, "Managed", AsmName))) return d;
        }
        return null;
    }

    static string FindGame()
    {
        var libs = new List<string>();
        foreach (var root in new[] { @"C:\Program Files (x86)\Steam", @"C:\Program Files\Steam" })
        {
            libs.Add(root);
            var vdf = Path.Combine(root, "steamapps", "libraryfolders.vdf");
            if (File.Exists(vdf))
                foreach (var line in File.ReadAllLines(vdf))
                {
                    var t = line.Trim();
                    if (t.StartsWith("\"path\"")) libs.Add(t.Substring(6).Trim().Trim('"').Replace(@"\\", @"\"));
                }
        }
        foreach (var l in libs.Distinct())
        {
            var g = Path.Combine(l, "steamapps", "common", "Fatum Betula");
            if (FindData(g) != null) return g;
        }
        if (FindData(Directory.GetCurrentDirectory()) != null) return Directory.GetCurrentDirectory();
        Console.Write("Cole aqui a pasta do jogo (onde fica 'Fatum Betula.exe'): ");
        var input = Console.ReadLine()?.Trim().Trim('"');
        return string.IsNullOrEmpty(input) ? null : input;
    }

    static string Sha(byte[] b) { using (var s = SHA256.Create()) return BitConverter.ToString(s.ComputeHash(b)).Replace("-", "").ToLowerInvariant(); }

    class Tex { public string name, file, orig, neu; public long offset; public int size; }

    static List<Tex> Manifest()
    {
        // manifest.txt: nome|arquivo|offset|tamanho|sha_original|sha_novo
        return File.ReadAllLines(Path.Combine(Here, "dados", "manifest.txt"), Encoding.UTF8)
            .Where(l => l.Trim().Length > 0)
            .Select(l => l.Split('|'))
            .Select(p => new Tex { name = p[0], file = p[1].Replace('/', '\\'), offset = long.Parse(p[2]), size = int.Parse(p[3]), orig = p[4], neu = p[5] }).ToList();
    }

    static byte[] ReadAt(string path, long off, int size)
    {
        using (var f = File.OpenRead(path)) { if (f.Length < off + size) return null; f.Position = off; var b = new byte[size]; int r = 0; while (r < size) { int n = f.Read(b, r, size - r); if (n <= 0) return null; r += n; } return b; }
    }

    static void WriteAt(string path, long off, byte[] data)
    {
        using (var f = new FileStream(path, FileMode.Open, FileAccess.Write)) { f.Position = off; f.Write(data, 0, data.Length); }
    }

    static void Install(string data)
    {
        string managed = Path.Combine(data, "Managed");
        string asmPath = Path.Combine(managed, AsmName);
        string bdir = Path.Combine(data, BackupDir);
        string origSha = File.ReadAllText(Path.Combine(Here, "dados", "assembly_sha.txt")).Trim();
        var texs = Manifest();

        // 1) Conferir tudo antes de mexer em qualquer coisa.
        byte[] asmOrig;
        string bkAsm = Path.Combine(bdir, AsmName);
        var cur = File.ReadAllBytes(asmPath);
        if (Sha(cur) == origSha) asmOrig = cur;
        else if (File.Exists(bkAsm) && Sha(File.ReadAllBytes(bkAsm)) == origSha) asmOrig = File.ReadAllBytes(bkAsm); // reinstalação
        else throw new Exception("Esta versão do jogo é diferente da que foi traduzida (o jogo pode ter sido atualizado).\nNada foi alterado. Se você mexeu nos arquivos, use 'Verificar integridade dos arquivos' na Steam e tente de novo.");

        foreach (var t in texs)
        {
            var p = Path.Combine(data, t.file);
            if (!File.Exists(p)) throw new Exception("Arquivo do jogo não encontrado: " + t.file + "\nNada foi alterado.");
            var b = ReadAt(p, t.offset, t.size);
            var h = b == null ? "" : Sha(b);
            if (h != t.orig && h != t.neu) throw new Exception("A imagem '" + t.name + "' não confere com a versão traduzida.\nNada foi alterado.");
            if (!File.Exists(Path.Combine(Here, "dados", "imagens", t.name + ".bin"))) throw new Exception("Faltando arquivo do pacote: " + t.name + ".bin");
        }

        // 2) Gerar o código traduzido em memória (falha aqui não altera nada).
        Console.WriteLine("Preparando o código do jogo...");
        byte[] patched = PatchAssembly(asmOrig, out int nText, out int nInit, out int nEmpty);
        if (nText < 10 || nInit < 1 || nEmpty < 1) throw new Exception($"Não consegui aplicar a tradução no código (texto={nText}, init={nInit}, vazio={nEmpty}). Nada foi alterado.");

        // 3) Backup dos originais (só na primeira vez).
        Directory.CreateDirectory(bdir);
        if (!File.Exists(bkAsm)) File.WriteAllBytes(bkAsm, asmOrig);
        foreach (var t in texs)
        {
            var bk = Path.Combine(bdir, t.name + ".orig");
            if (!File.Exists(bk))
            {
                var b = ReadAt(Path.Combine(data, t.file), t.offset, t.size);
                if (Sha(b) == t.orig) File.WriteAllBytes(bk, b);
            }
        }

        // 4) Aplicar.
        File.Copy(Path.Combine(Here, "dados", HelperName), Path.Combine(managed, HelperName), true);
        File.WriteAllBytes(asmPath, patched);
        Console.WriteLine($"Textos: OK ({nText} pontos de exibição traduzidos)");
        foreach (var t in texs)
        {
            var nb = File.ReadAllBytes(Path.Combine(Here, "dados", "imagens", t.name + ".bin"));
            if (nb.Length != t.size || Sha(nb) != t.neu) throw new Exception("Arquivo do pacote corrompido: " + t.name + ".bin (baixe o pacote de novo)");
            WriteAt(Path.Combine(data, t.file), t.offset, nb);
        }
        Console.WriteLine($"Imagens: OK ({texs.Count} imagens traduzidas)");
        Console.ForegroundColor = ConsoleColor.Green;
        Console.WriteLine("\nTradução instalada! Abra o jogo normalmente pela Steam.");
        Console.ResetColor();
    }

    static byte[] PatchAssembly(byte[] asm, out int nText, out int nInit, out int nEmpty)
    {
        nText = nInit = nEmpty = 0;
        var mod = ModuleDefMD.Load(asm);
        var helperAsm = new AssemblyRefUser("FatumBetula.PTBR", new Version(0, 0, 0, 0));
        var helperType = new TypeRefUser(mod, "FatumBetulaPTBR", "PTBR", helperAsm);
        var tSig = MethodSig.CreateStatic(mod.CorLibTypes.String, mod.CorLibTypes.String);
        var tRef = new MemberRefUser(mod, "T", tSig, helperType);
        var initRef = new MemberRefUser(mod, "Init", MethodSig.CreateStatic(mod.CorLibTypes.Void), helperType);

        foreach (var type in mod.GetTypes())
            foreach (var m in type.Methods)
            {
                if (!m.HasBody) continue;
                var ins = m.Body.Instructions;
                for (int i = 0; i < ins.Count; i++)
                {
                    var x = ins[i];
                    if (x.OpCode == OpCodes.Ldstr && (string)x.Operand == "EMPTY") { x.Operand = "VAZIO"; nEmpty++; }
                    if ((x.OpCode == OpCodes.Callvirt || x.OpCode == OpCodes.Call) && x.Operand is IMethod im
                        && im.Name == "set_text" && im.DeclaringType != null && im.DeclaringType.FullName == "UnityEngine.UI.Text")
                    {
                        ins.Insert(i, Instruction.Create(OpCodes.Call, tRef)); i++; nText++;
                    }
                }
                if (m.Name == "Start" && !m.IsStatic && m.Parameters.Count == 1 && !type.FullName.StartsWith("ES3") && !type.FullName.StartsWith("InControl"))
                {
                    ins.Insert(0, Instruction.Create(OpCodes.Call, initRef)); nInit++;
                }
                if (m.Body.Instructions.Count > 0) { m.Body.SimplifyBranches(); m.Body.OptimizeBranches(); }
            }
        using (var ms = new MemoryStream()) { mod.Write(ms); return ms.ToArray(); }
    }

    static void Uninstall(string data)
    {
        string managed = Path.Combine(data, "Managed");
        string bdir = Path.Combine(data, BackupDir);
        if (!Directory.Exists(bdir)) throw new Exception("Não achei o backup. A tradução não parece estar instalada.\nSe quiser, use 'Verificar integridade dos arquivos' na Steam para restaurar o jogo.");
        var bkAsm = Path.Combine(bdir, AsmName);
        if (File.Exists(bkAsm)) File.Copy(bkAsm, Path.Combine(managed, AsmName), true);
        foreach (var t in Manifest())
        {
            var bk = Path.Combine(bdir, t.name + ".orig");
            if (File.Exists(bk)) WriteAt(Path.Combine(data, t.file), t.offset, File.ReadAllBytes(bk));
        }
        var h = Path.Combine(managed, HelperName); if (File.Exists(h)) File.Delete(h);
        Directory.Delete(bdir, true);
        Console.ForegroundColor = ConsoleColor.Green;
        Console.WriteLine("Tradução removida. O jogo voltou ao original em inglês.");
        Console.ResetColor();
    }
}
