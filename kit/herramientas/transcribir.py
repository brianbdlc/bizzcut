"""Transcrit le reel déjà coupé avec des temps par mot et laisse un BROUILLON de sous-titres dans le style caso-cliente.

Usage (depuis la racine du dépôt, avec l'environnement activé : source .venv/bin/activate) :
    python kit/herramientas/transcribir.py proyectos/<reel>/salida/corte.mp4 proyectos/<reel>

Laisse dans le dossier du reel :
    palabras.json        chaque mot avec son début et sa fin en secondes  [{"p": "Allo", "d": 0.12, "h": 0.40}, ...]
    transcripcion.txt    phrases avec leurs temps, pour lire et corriger
    bloques_borrador.js  BLOQUES prêts à coller dans capa_subs.html (à réviser : voir docs/02-subtitulos.md)

IMPORTANT : transcrit la vidéo DÉJÀ COUPÉE (celle qui sort de armar.py --solo-corte), pas les prises brutes :
les temps des sous-titres doivent être ceux du reel final.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import wave

import numpy as np

# mots qui sont presque jamais la "clé" d'un bloc
VIDES = set("""à au aux avec ça ce ces cet cette dans de des du elle elles en es est était étaient été et eu il ils j je
la le les leur leurs lui ma mais me même mes moi mon ne nos notre nous on ou où par pas plus pour qu que qui sa se ses
si son sur ta te tes toi ton tu un une vos votre vous c d l m n s t y aussi comme quand plus moins trop très tsé genre
pis là ben fait""".split())


def extraer_audio(video, wav):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(video), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "16000",
                    "-c:a", "pcm_s16le", str(wav)], check=True)


def transcribir(wav, modelo, idioma):
    from faster_whisper import WhisperModel
    w = wave.open(str(wav))
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language=idioma, word_timestamps=True, beam_size=5)
    frases, palabras = [], []
    for s in segs:
        frases.append((s.start, s.end, s.text.strip()))
        for x in s.words or []:
            palabras.append({"p": x.word.strip(), "d": round(x.start, 2), "h": round(x.end, 2)})
    return frases, palabras


def bloques(palabras, max_pal=4, pausa=0.25):
    """Regroupe en blocs de 1 à 4 mots, en coupant aux pauses et à la ponctuation. Choisit comme clé le mot plein le plus long."""
    grupos, actual = [], []
    for i, w in enumerate(palabras):
        actual.append(w)
        sig = palabras[i + 1] if i + 1 < len(palabras) else None
        fin_frase = re.search(r"[.?!…]$", w["p"])   # les virgules ne coupent pas le bloc
        if len(actual) >= max_pal or fin_frase or sig is None or sig["d"] - w["h"] > pausa:
            grupos.append(actual)
            actual = []
    out = []
    for gi, g in enumerate(grupos):
        limpias = [re.sub(r"[^\wàâäéèêëïîôöùûüç]", "", w["p"].lower()) for w in g]
        candidatas = [i for i, l in enumerate(limpias) if l not in VIDES] or list(range(len(g)))
        k = max(candidatas, key=lambda i: (len(limpias[i]), i))   # égalité : le dernier (la clé ferme souvent le bloc)
        t0 = g[0]["d"]
        t1 = grupos[gi + 1][0]["d"] if gi + 1 < len(grupos) else g[-1]["h"] + 0.4
        out.append({"t0": round(t0, 2), "t1": round(min(t1, g[-1]["h"] + 1.2), 2),
                    "relleno": [(w["p"], w["d"]) for w in g[:k]], "clave": (g[k]["p"], g[k]["d"]),
                    "remate": [(w["p"], w["d"]) for w in g[k + 1:]]})
    return out


def limpia(w):
    """Sans points, virgules ni points de suspension à la fin (le style ne les affiche pas) ; ?! restent."""
    return re.sub(r"[.,;:…]+$", "", w)


def a_js(bs):
    q = lambda s: json.dumps(s, ensure_ascii=False)
    lineas = ["// BROUILLON généré par transcribir.py : révise les mots, les clés, les coupures et les invité·e·s avant de rendre.",
              "const BLOQUES = ["]
    for b in bs:
        partes = []
        if b["relleno"]:
            partes.append('R("relleno", [' + ", ".join(f"[{q(limpia(w))}, {t}]" for w, t in b["relleno"]) + "])")
        partes.append(f'R("clave", [[{q(limpia(b["clave"][0]))}, {b["clave"][1]}]])')
        if b["remate"]:
            partes.append('R("remate", [' + ", ".join(f"[{q(limpia(w))}, {t}]" for w, t in b["remate"]) + "])")
        lineas.append(f'  B({b["t0"]:.2f}, {b["t1"]:.2f}, [{", ".join(partes)}]),')
    lineas.append("];")
    return "\n".join(lineas) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("carpeta", help="dossier du reel (proyectos/<reel>)")
    ap.add_argument("--modelo", default="large-v3-turbo", help="modèle Whisper : large-v3-turbo (par défaut : rapide et précis), medium, small (plus rapide), large-v3 (le plus lent)")
    ap.add_argument("--idioma", default="fr")
    a = ap.parse_args()
    dest = pathlib.Path(a.carpeta)
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wav = pathlib.Path(tmp) / "audio.wav"
        extraer_audio(a.video, wav)
        print(f"Transcription avec Whisper {a.modelo} (la première fois télécharge le modèle)…", file=sys.stderr)
        frases, palabras = transcribir(wav, a.modelo, a.idioma)
    (dest / "palabras.json").write_text(json.dumps(palabras, ensure_ascii=False, indent=0))
    (dest / "transcripcion.txt").write_text("\n".join(f"[{d:6.2f} - {h:6.2f}] {t}" for d, h, t in frases) + "\n")
    (dest / "bloques_borrador.js").write_text(a_js(bloques(palabras)))
    print(f"{len(palabras)} mots → {dest}/palabras.json, transcripcion.txt, bloques_borrador.js")
    comparar_con_esperado(pathlib.Path(a.video), palabras)


def comparar_con_esperado(video, palabras):
    """Si la vidéo est une coupe de armar.py, compare ce qu'on entend avec les phrases choisies : mots mangés ou ajoutés."""
    esp = video.with_name("corte_esperado.json")
    if not esp.exists():
        return
    import difflib
    n = lambda t: re.sub(r"[^\wàâäéèêëïîôöùûüç ]", " ", t.lower()).split()
    piezas = json.loads(esp.read_text())
    esperado = [w for p in piezas for w in n(p["texto"])]
    oido = [(w2, x["d"]) for x in palabras for w2 in n(x["p"])]
    sm = difflib.SequenceMatcher(None, esperado, [w for w, _ in oido], autojunk=False)
    problemas = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        t = oido[j1][1] if j1 < len(oido) else (oido[-1][1] if oido else 0)
        problemas.append(f"  {t:6.2f} s  on attendait «{' '.join(esperado[i1:i2]) or '—'}» et on entend «{' '.join(w for w, _ in oido[j1:j2]) or '—'}»")
    if problemas:
        print(f"\n⚠ La coupe ne correspond pas exactement aux phrases choisies ({len(problemas)} différences). Vérifie à l'oreille ou "
              "ajuste 'aire_antes' / 'aire_despues' / les ids. Certaines ne sont que des erreurs de transcription :\n" + "\n".join(problemas))
    else:
        print("✓ La coupe dit exactement les phrases choisies : aucun mot mangé ni ajouté.")


if __name__ == "__main__":
    main()
