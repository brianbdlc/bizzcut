"""Inventaire des PRISES BRUTES : ce que dit chaque prise, quelles phrases se répètent et laquelle utiliser.

C'est la première étape quand il arrive beaucoup de prises et que "rien n'a de sens encore". Transcrit chaque prise une
seule fois (reste en cache : si on ajoute des prises, seules les nouvelles sont transcrites). Tout reste dans <dossier>/_inventario/ :
    inventario.md   résumé par prise + toutes les phrases avec leur id et leurs temps + groupes de phrases répétées
    frases.json     les mêmes phrases, pour armar.py ("frases": ["A001#3", "A001#4"])
    tomas.jpg       une miniature par prise (cadrage : caméra, écran, B-roll…)
    cache/          transcriptions par prise (ne pas supprimer : ça économise des heures)

Usage (depuis la racine du dépôt, avec l'environnement activé) :
    python kit/herramientas/inventario.py material/2026-12-sesion-clinica
    python kit/herramientas/inventario.py proyectos/<reel>/tomas --modelo medium

Marques dans inventario.md :
    ★  phrase recommandée de son groupe (la dernière prise complète : habituellement la bonne)
    ⟲  phrase répétée ailleurs (voir son groupe G#)
    ✂  faux départ : commence comme la phrase suivante et s'arrête
    ·· longue pause avant la phrase (secondes)

Silences : chaque passage sans voix de 0,8 s ou plus est mesuré par le MOUVEMENT de l'image. Pas tous les silences ne sont de trop :
    ▲ avec mouvement : montre quelque chose, écrit, pointe, geste, réaction, B-roll → probablement intentionnel : regarder avant de couper
    · immobile : temps mort, attente, faux départ → normalement ça se coupe
Pour ceux de 1,2 s ou plus, laisse 3 photogrammes dans silencios/<prise>_<seconde>.jpg, pour voir ce qui se passe.
"""
import argparse
import difflib
import io
import json
import pathlib
import re
import subprocess
import sys
import wave

import numpy as np

EXT = {".mov", ".mp4", ".m4v", ".mkv", ".avi", ".mts", ".webm"}
PAUSA_FRASE = 0.55       # un silencio así separa dos frases
MIN_PAL_GRUPO = 4        # frases más cortas no se agrupan (demasiado comunes)


def probe(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate:stream_side_data=rotation",
                        "-of", "json", str(f)], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), {})
    a = any(s.get("codec_type") == "audio" for s in d.get("streams", []))
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        rot = int(sd.get("rotation", 0) or 0)
    w, h = v.get("width", 0), v.get("height", 0)
    if abs(rot) in (90, 270):
        w, h = h, w
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    fps = round(float(num) / float(den or 1), 2) if float(den or 1) else 0
    return {"dur": round(float(d.get("format", {}).get("duration", 0)), 2), "w": w, "h": h, "fps": fps, "audio": a}


def audio16k(f):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                       capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768


def transcribir(modelo, audio):
    segs, info = modelo.transcribe(audio, language="fr", word_timestamps=True, beam_size=5, vad_filter=True,
                                   vad_parameters={"min_silence_duration_ms": 400})
    return [{"p": w.word.strip(), "d": round(w.start, 2), "h": round(w.end, 2)} for s in segs for w in (s.words or [])]


def norm(t):
    t = t.lower()
    t = re.sub(r"[^\wàâäéèêëïîôöùûüç ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def sanear(palabras):
    """Whisper étire parfois un mot court jusqu'au début de la prise ou jusqu'à une pause : on le ramène à une durée raisonnable."""
    for w in palabras:
        letras = len(re.sub(r"[^\wàâäéèêëïîôöùûüç]", "", w["p"]))
        maximo = 0.12 + 0.11 * letras
        if w["h"] - w["d"] > maximo + 0.5:
            w["d"] = round(w["h"] - maximo, 2)
    return palabras


def movimiento(f, dur):
    """Différence moyenne entre photogrammes (0-255) à 5 fps, sur une petite version en gris : combien l'image bouge."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), "-vf", "fps=5,scale=64:114,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, dtype=np.uint8)
    n = len(x) // (64 * 114)
    if n < 2:
        return []
    fr = x[:n * 64 * 114].reshape(n, -1).astype(np.int16)
    return [0.0] + [round(float(v), 2) for v in np.abs(np.diff(fr, axis=0)).mean(1)]


def silencios_de(t, minimo=0.8):
    """Passages sans voix de la prise, avec leur mouvement moyen."""
    pal, dur, mov = t["palabras"], t["info"]["dur"], t.get("movimiento") or []
    cortes = [0.0] + [x for w in pal for x in (w["d"], w["h"])] + [dur]
    out = []
    for a, b in zip(cortes[0::2], cortes[1::2]):
        if b - a >= minimo:
            seg = mov[int(a * 5) + 1:int(b * 5) + 1]
            m = round(float(np.mean(seg)), 1) if seg else 0.0
            out.append({"d": round(a, 2), "h": round(b, 2), "mov": m, "accion": m >= 2.0})
    return out


def fotos_silencio(t, s, carpeta, fnt):
    from PIL import Image, ImageDraw
    ims = []
    for x in (s["d"] + 0.15, (s["d"] + s["h"]) / 2, s["h"] - 0.15):
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{x:.2f}", "-i", str(t["archivo"]), "-frames:v", "1",
                            "-vf", "scale=200:-2", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True)
        if r.stdout:
            im = Image.open(io.BytesIO(r.stdout)).convert("RGB")
            ImageDraw.Draw(im).text((4, 4), f"{x:.1f}s", fill=(255, 255, 0), font=fnt)
            ims.append(im)
    if ims:
        hoja = Image.new("RGB", (sum(i.width + 4 for i in ims), max(i.height for i in ims)), (20, 20, 20))
        x = 0
        for im in ims:
            hoja.paste(im, (x, 0)); x += im.width + 4
        hoja.save(carpeta / f"{t['stem']}_{s['d']:.1f}.jpg", quality=80)


def frases_de(palabras, stem):
    palabras = sanear(palabras)
    out, actual = [], []
    for i, w in enumerate(palabras):
        actual.append(w)
        sig = palabras[i + 1] if i + 1 < len(palabras) else None
        # une phrase se termine par un point / point d'interrogation ou un long silence : ça regroupe bien les répétitions
        if sig is None or sig["d"] - w["h"] > PAUSA_FRASE or re.search(r"[.?!…]$", w["p"]):
            out.append(actual)
            actual = []
    frases = []
    for n, f in enumerate(out, 1):
        texto = " ".join(w["p"] for w in f)
        frases.append({"id": f"{stem}#{n}", "d": f[0]["d"], "h": f[-1]["h"], "texto": texto, "palabras": f})
    for i, fr in enumerate(frases):
        fr["pausa_antes"] = round(fr["d"] - frases[i - 1]["h"], 2) if i else round(fr["d"], 2)
    return frases


def agrupar(todas):
    """Phrases répétées (dans la même prise ou dans d'autres) : mêmes mots à ≥ 70 %."""
    n = len(todas)
    padre = list(range(n))

    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    toks = [norm(f["texto"]).split() for f in todas]
    for i in range(n):
        if len(toks[i]) < MIN_PAL_GRUPO:
            continue
        for j in range(i + 1, n):
            if len(toks[j]) < MIN_PAL_GRUPO or abs(len(toks[i]) - len(toks[j])) > max(len(toks[i]), len(toks[j])) * 0.6:
                continue
            sm = difflib.SequenceMatcher(None, toks[i], toks[j], autojunk=False)
            # une phrase peut être la version coupée de l'autre : on compare par rapport à la plus courte
            iguales = sum(b.size for b in sm.get_matching_blocks())
            if iguales / min(len(toks[i]), len(toks[j])) >= 0.7 and iguales >= MIN_PAL_GRUPO:
                padre[raiz(j)] = raiz(i)
    grupos = {}
    for i in range(n):
        grupos.setdefault(raiz(i), []).append(i)
    k = 0
    for miembros in grupos.values():
        if len(miembros) < 2:
            continue
        k += 1
        largo = max(len(toks[m]) for m in miembros)
        completas = [m for m in miembros if len(toks[m]) >= largo * 0.85]
        mejor = max(completas, key=lambda m: (todas[m]["orden_toma"], todas[m]["d"]))   # la dernière complète
        for m in miembros:
            todas[m]["grupo"] = f"G{k}"
            todas[m]["recomendada"] = m == mejor
    return k


def arranques_falsos(frases):
    for a, b in zip(frases, frases[1:]):
        ta, tb = norm(a["texto"]).split(), norm(b["texto"]).split()
        if 1 <= len(ta) < len(tb) and tb[:len(ta)] == ta[:len(tb)] and len(ta) <= 6:
            a["arranque_falso"] = True


def miniaturas(tomas, destino):
    from PIL import Image, ImageDraw, ImageFont
    fuentes = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]
    ruta_f = next((f for f in fuentes if pathlib.Path(f).exists()), None)
    fnt = ImageFont.truetype(ruta_f, 16) if ruta_f else ImageFont.load_default()
    ims = []
    for t in tomas:
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(max(0.0, t["info"]["dur"] * 0.3)), "-i", str(t["archivo"]),
                            "-frames:v", "1", "-vf", "scale=180:320:force_original_aspect_ratio=decrease,pad=180:320:(ow-iw)/2:(oh-ih)/2",
                            "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True)
        if not r.stdout:
            continue
        im = Image.open(io.BytesIO(r.stdout)).convert("RGB")
        d = ImageDraw.Draw(im)
        txt = f"{t['stem']} · {t['info']['dur']:.0f}s"
        b = d.textbbox((4, 4), txt, font=fnt)
        d.rectangle((b[0] - 3, b[1] - 2, b[2] + 3, b[3] + 2), fill=(0, 0, 0))
        d.text((4, 4), txt, fill=(255, 255, 255), font=fnt)
        ims.append(im)
    if not ims:
        return
    cols = min(8, len(ims))
    filas = -(-len(ims) // cols)
    hoja = Image.new("RGB", (cols * 184, filas * 324), (25, 25, 25))
    for k, im in enumerate(ims):
        hoja.paste(im, ((k % cols) * 184 + 2, (k // cols) * 324 + 2))
    hoja.save(destino, quality=85)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpeta", help="dossier avec les prises brutes")
    ap.add_argument("--salida", help="où laisser l'inventaire (par défaut : <dossier>/_inventario)")
    ap.add_argument("--modelo", default="large-v3-turbo", help="modèle Whisper (large-v3-turbo par défaut ; medium ou small sont plus rapides)")
    a = ap.parse_args()
    carpeta = pathlib.Path(a.carpeta).resolve()
    sal = pathlib.Path(a.salida).resolve() if a.salida else carpeta / "_inventario"
    (sal / "cache").mkdir(parents=True, exist_ok=True)
    archivos = sorted(f for f in carpeta.rglob("*") if f.suffix.lower() in EXT and not f.name.startswith(".") and "_inventario" not in f.parts)
    if not archivos:
        sys.exit(f"Aucune vidéo dans {carpeta}")
    stems = {}
    modelo = None
    tomas = []
    for k, f in enumerate(archivos):
        stem = f.stem.replace("#", "_")
        if stem in stems:                      # même nom dans des sous-dossiers différents
            stem = f"{f.parent.name}_{stem}"
        stems[stem] = f
        cache = sal / "cache" / f"{stem}.json"
        firma = {"tam": f.stat().st_size, "mtime": int(f.stat().st_mtime), "modelo": a.modelo}
        datos = json.loads(cache.read_text()) if cache.exists() else None
        if not datos or datos.get("firma") != firma:
            info = probe(f)
            palabras = []
            if info["audio"]:
                if modelo is None:
                    from faster_whisper import WhisperModel
                    print(f"Chargement de Whisper {a.modelo} (la première fois le télécharge)…", file=sys.stderr)
                    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
                print(f"[{k + 1}/{len(archivos)}] transcription de {f.name} ({info['dur']:.0f} s)…", file=sys.stderr, flush=True)
                palabras = transcribir(modelo, audio16k(f))
            datos = {"firma": firma, "info": info, "palabras": palabras}
            cache.write_text(json.dumps(datos, ensure_ascii=False))
        if "movimiento" not in datos:
            datos["movimiento"] = movimiento(f, datos["info"]["dur"])
            cache.write_text(json.dumps(datos, ensure_ascii=False))
        else:
            print(f"[{k + 1}/{len(archivos)}] {f.name} : déjà en cache", file=sys.stderr)
        tomas.append({"stem": stem, "archivo": f, "info": datos["info"], "palabras": datos["palabras"], "orden": k,
                      "movimiento": datos.get("movimiento", [])})

    todas = []
    for t in tomas:
        t["frases"] = frases_de(t["palabras"], t["stem"])
        arranques_falsos(t["frases"])
        for fr in t["frases"]:
            fr["orden_toma"] = t["orden"]
            todas.append(fr)
    ngrupos = agrupar(todas)

    # frases.json (utilisé par armar.py)
    rel = lambda p: str(pathlib.Path(p).resolve())
    (sal / "frases.json").write_text(json.dumps({
        "tomas": {t["stem"]: {"archivo": rel(t["archivo"]), **t["info"]} for t in tomas},
        "frases": [{"id": fr["id"], "toma": fr["id"].split("#")[0], "d": fr["d"], "h": fr["h"], "texto": fr["texto"],
                    "grupo": fr.get("grupo"), "recomendada": fr.get("recomendada", False), "arranque_falso": fr.get("arranque_falso", False),
                    "palabras": fr["palabras"]} for fr in todas],
        "silencios": {t["stem"]: silencios_de(t) for t in tomas}}, ensure_ascii=False, indent=1))

    # inventario.md
    L = [f"# Inventaire des prises · {carpeta.name}", "",
         f"{len(tomas)} prises · {sum(t['info']['dur'] for t in tomas) / 60:.1f} min de matériel · {len(todas)} phrases · {ngrupos} groupes de phrases répétées", "",
         "Miniatures : `tomas.jpg`. Ids de phrase pour `montaje.json` : `\"frases\": [\"A001#3\", \"A001#4\"]`.", "",
         "| Prise | Durée | Format | Voix | Commence par |", "|---|---|---|---|---|"]
    for t in tomas:
        i = t["info"]
        voz = sum(w["h"] - w["d"] for w in t["palabras"])
        ini = " ".join(w["p"] for w in t["palabras"][:10]) or "(sans voix)"
        fmt = f"{i['w']}×{i['h']} {i['fps']:g}fps" + ("" if i["audio"] else " · sin audio")
        L.append(f"| {t['stem']} | {i['dur']:.1f} s | {fmt} | {100 * voz / max(i['dur'], .1):.0f} % | {ini} |")
    for t in tomas:
        L += ["", f"## {t['stem']}  ·  `{t['archivo'].name}`  ·  {t['info']['dur']:.1f} s", ""]
        if not t["frases"]:
            L.append("_(sans voix : B-roll ou prise muette)_")
        sil = {s_["h"]: s_ for s_ in silencios_de(t)}
        t["silencios"] = list(sil.values())
        def linea_sil(s_):
            return (f"  - {'▲' if s_['accion'] else '·'} silence {s_['d']:.2f}–{s_['h']:.2f} ({s_['h'] - s_['d']:.1f} s) "
                    f"{'avec mouvement' if s_['accion'] else 'immobile'} [{s_['mov']}]")
        for fr in t["frases"]:
            if fr["d"] in sil:
                L.append(linea_sil(sil.pop(fr["d"])))
            marcas = ""
            if fr.get("grupo"):
                marcas += f" {'★' if fr.get('recomendada') else '⟲'}{fr['grupo']}"
            if fr.get("arranque_falso"):
                marcas += " ✂"
            pausa = f" ··{fr['pausa_antes']:.1f}s" if fr["pausa_antes"] >= 1.5 else ""
            L.append(f"- `{fr['id']}` {fr['d']:7.2f}–{fr['h']:7.2f}{pausa}{marcas}  {fr['texto']}")
        for s_ in sil.values():                     # silences qui ne précèdent aucune phrase (fin de prise ou prise muette)
            L.append(linea_sil(s_))
    if ngrupos:
        L += ["", "## Phrases répétées", "", "★ = recommandée (la dernière complète). Écoute-les en cas de doute : parfois la bonne est une autre.", ""]
        por = {}
        for fr in todas:
            if fr.get("grupo"):
                por.setdefault(fr["grupo"], []).append(fr)
        for g in sorted(por, key=lambda x: int(x[1:])):
            L.append(f"**{g}**")
            for fr in por[g]:
                L.append(f"- {'★' if fr.get('recomendada') else '  '} `{fr['id']}` {fr['texto']}")
            L.append("")
    (sal / "inventario.md").write_text("\n".join(L) + "\n")
    miniaturas(tomas, sal / "tomas.jpg")
    from PIL import ImageFont
    fuentes = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    ruta_f = next((x for x in fuentes if pathlib.Path(x).exists()), None)
    fnt = ImageFont.truetype(ruta_f, 16) if ruta_f else ImageFont.load_default()
    (sal / "silencios").mkdir(exist_ok=True)
    for t in tomas:
        for s_ in t["silencios"]:
            if s_["h"] - s_["d"] >= 1.2:
                fotos_silencio(t, s_, sal / "silencios", fnt)
    print(f"prêt : {sal}/inventario.md · frases.json · tomas.jpg")


if __name__ == "__main__":
    main()
