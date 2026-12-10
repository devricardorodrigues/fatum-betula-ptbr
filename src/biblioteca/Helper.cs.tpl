using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;

namespace FatumBetulaPTBR
{
    // Tradução PT-BR de Fatum Betula. Traduz o texto só na hora de exibir; a lógica do jogo continua em inglês.
    public static class PTBR
    {
        static readonly Dictionary<string, string> D = Build(new string[] {
/*ROWS*/
        });
        static readonly Dictionary<string, string> Scenes = Build(new string[] {
/*SCENES*/
        });
        static bool started;

        static Dictionary<string, string> Build(string[] a)
        {
            var d = new Dictionary<string, string>(a.Length / 2);
            for (int i = 0; i + 1 < a.Length; i += 2) d[a[i]] = a[i + 1];
            return d;
        }

        public static string T(string s)
        {
            if (string.IsNullOrEmpty(s)) return s;
            string r;
            if (D.TryGetValue(s, out r)) return r;
            int i = s.IndexOf(" - ");
            if (i > 0 && Scenes.TryGetValue(s.Substring(0, i), out r)) return r + s.Substring(i);
            return s;
        }

        public static void Init()
        {
            if (started) return;
            started = true;
            try { SceneManager.sceneLoaded += OnLoaded; } catch { }
            TranslateAll();
        }

        static void OnLoaded(Scene s, LoadSceneMode m) { TranslateAll(); }

        public static void TranslateAll()
        {
            try
            {
                foreach (var t in Resources.FindObjectsOfTypeAll<Text>())
                {
                    if (t == null) continue;
                    var n = t.gameObject.name;
                    if (n == "LiquidText" || n == "LiquidLabel") Fit(t, false, 6);
                    var cur = t.text; var tr = T(cur);
                    if (!ReferenceEquals(cur, tr) && cur != tr) t.text = tr;
                }
            }
            catch (System.Exception e) { Debug.LogWarning("PTBR: " + e.Message); }
        }

        static void Fit(Text t, bool wrap, int min)
        {
            if (t.resizeTextForBestFit) return;
            if (wrap) t.horizontalOverflow = HorizontalWrapMode.Wrap;
            t.resizeTextMaxSize = t.fontSize;
            t.resizeTextMinSize = Mathf.Min(min, t.fontSize);
            t.resizeTextForBestFit = true;
        }
    }
}
