#!/usr/bin/env python3
"""Mäter om rösten säger "Reset" rätt ("Ri-sett") eller fel ("Räsett").

    python3 tools/uttal.py röst.mp3 [fler.mp3 ...]

Tal-till-text hör inte skillnaden. Här hittas varje "Reset" med stable-ts, och vokalen
före s-ljudet mäts (formanten F1: rätt ca 320-450 Hz, fel ca 600-800 Hz).
Avslutar med kod 1 om något "Reset" är FEL eller OSÄKERT. Behöver praat-parselmouth.
"""
import os, re, statistics, subprocess, sys, tempfile

try:
    import parselmouth
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '--break-system-packages', '-q', 'praat-parselmouth'], check=True)
    import parselmouth

GRANS = 520


def vokal(ljud, start, slut):
    """F1 och F2 i slutet av den tonande biten före det första s-ljudet i ordet."""
    a = max(0, start - 0.3)
    bit = ljud.extract_part(a, min(ljud.xmax, slut + 0.25))
    fo = bit.to_formant_burg(0.01, 5, 5500, 0.025)
    ton = bit.to_pitch(0.01, 75, 500)
    st = bit.to_intensity(75, 0.01)
    topp = parselmouth.praat.call(st, 'Get maximum', 0, 0, 'Parabolic')
    n = int(bit.duration / 0.01)
    tal = [(i * 0.01, ton.get_value_at_time(i * 0.01) > 0 and (st.get_value(i * 0.01) or 0) > topp - 14) for i in range(1, n)]
    # s-ljudet: första tonlösa biten på minst 60 ms efter minst 80 ms ton (ordets starttid kan ligga lite sent)
    for k in range(8, len(tal) - 6):
        if tal[k][0] > start - a - 0.06 and not any(v for _, v in tal[k:k + 6]) and sum(v for _, v in tal[k - 9:k]) >= 7:
            tid = tal[k][0]
            prov = [tid - 0.03 - j * 0.01 for j in range(7)]
            f1 = [fo.get_value_at_time(1, t) for t in prov]; f2 = [fo.get_value_at_time(2, t) for t in prov]
            f1 = [x for x in f1 if x == x]; f2 = [x for x in f2 if x == x]
            if f1 and f2:
                return statistics.median(f1), statistics.median(f2)
    return None


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    import stable_whisper
    modell = stable_whisper.load_model('small')
    fel = False
    for fil in sys.argv[1:]:
        with tempfile.TemporaryDirectory() as d:
            wav = os.path.join(d, 'r.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', fil, '-ac', '1', '-ar', '16000', wav], check=True)
            ord_ = modell.transcribe(wav, language='sv', verbose=None).all_words()
            ljud = parselmouth.Sound(wav)
        print(os.path.basename(fil), flush=True)
        # namnet hörs ibland som "Recet", "Räset", "Risett" ...
        traff = [w for w in ord_ if re.match(r'^(r[eiäa]+[-\s]?[sc]+[eä]t+)', w.word.strip().lower())]
        if not traff:
            print('  hittade inget "Reset": kontrollera själv'); fel = True
        for w in traff:
            v = vokal(ljud, w.start, w.end)
            if not v:
                print(f'  {w.start:6.2f} s  OSÄKERT: lyssna eller mät för hand'); fel = True; continue
            ok = v[0] < GRANS
            fel |= not ok
            print(f'  {w.start:6.2f} s  {"rätt" if ok else "FEL (Räsett)"}  F1 {v[0]:.0f}  F2 {v[1]:.0f}')
    sys.exit(1 if fel else 0)


if __name__ == '__main__':
    main()
