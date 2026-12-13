#!/usr/bin/env python3
"""
PhotoSynth - il sintetizzatore del Fotosintetizzatore.
Copyright (c) 2026 Ian Cecil Scott
Rilasciato con licenza MIT: libero di usarlo, modificarlo e condividerlo,
lasciando questa nota. Testo completo: https://opensource.org/license/mit

Due handpan generativi finti (drunken walk + scala pentatonica, sintesi
additiva, stereo, delay + riverbero) - versione SEMPLICE.

Come funziona, in due parole: genera UNA VOLTA SOLA una ventina di secondi
di musica (qualche secondo di attesa), poi la manda in loop dagli
altoparlanti finche' non premi Ctrl+C. Nessun calcolo in tempo reale,
nessun thread: e' lo stesso identico procedimento, gia' testato, con cui
vengono generati anche i file WAV.

Uso: python3 genera_handpan.py   (le librerie mancanti si installano da sole)
Per fermare: Ctrl+C nel terminale.

Se invece vuoi un file WAV invece dell'ascolto diretto, cambia MODE in
"render" qui sotto.
"""

import random
import time
import wave


def _ensure(pip_name, import_name=None):
    """Importa pip_name; se manca, lo installa da solo e riprova."""
    import_name = import_name or pip_name
    try:
        return __import__(import_name)
    except ImportError:
        print(f"Libreria mancante: '{pip_name}'. La installo adesso...")
        import subprocess
        import sys
        for extra_args in ([], ["--break-system-packages"]):
            try:
                subprocess.check_call(
                    [sys.executable, "-m", "pip", "install", "--quiet", *extra_args, pip_name]
                )
                return __import__(import_name)
            except subprocess.CalledProcessError:
                continue
        print(f"Non sono riuscito a installare automaticamente '{pip_name}'.")
        print(f"Apri un terminale e lancia a mano: pip install {pip_name}")
        raise SystemExit(1)


np = _ensure("numpy")
try:
    from scipy.signal import lfilter as _lfilter
except ImportError:
    _ensure("scipy")
    from scipy.signal import lfilter as _lfilter

# ======================= PARAMETRI =======================
MODE = "loop"             # "loop" = genera una volta e ascolta subito, in loop (default)
                           # "render" = salva un file WAV di lunghezza fissa
DURATION_SECONDS = 25      # quanto dura il materiale prima di ripetersi (modalita' "loop")
                           # oppure lunghezza del file WAV (modalita' "render")
SAMPLE_RATE = 44100

BPM = 350
BEAT_S = 60.0 / BPM

SCALE_PENTATONIC_MIN = [0, 3, 5, 7, 10]   # Do minore pentatonica
N_NOTES_PER_BLOCK = 48

DELAY_TIME_S = 0.42
DELAY_FEEDBACK = 0.42
DELAY_WET = 0.35

REVERB_WET = 0.30
COMB_DELAYS_MS = [29.7, 37.1, 41.1, 43.7]
COMB_FEEDBACK = 0.84
ALLPASS_DELAYS_MS = [5.0, 1.7]
ALLPASS_GAIN = 0.5

VOICE_HP1 = dict(
    root_midi=60, octave_range=2, step_size=0.5,
    note_dur_min=1.8, note_dur_max=3.5,
    gap_min=BEAT_S * 0.4, gap_max=BEAT_S * 1.3,
    timbre="A", pan=0.22,
)
VOICE_HP2 = dict(
    root_midi=72, octave_range=1, step_size=0.5,
    note_dur_min=2.0, note_dur_max=4.0,
    gap_min=BEAT_S * 0.8, gap_max=BEAT_S * 2.2,
    timbre="B", pan=0.78,
)

random.seed()


# ======================= PATTERN (drunken walk) =======================
def drunken_walk(n_steps, step_size=0.9, bound=1.0):
    val = 0.0
    out = []
    for _ in range(n_steps):
        val += random.uniform(-step_size, step_size)
        val = max(-bound, min(bound, val))
        out.append(val)
    return out


def walk_value_to_midi(v, root_midi, octave_range):
    span = len(SCALE_PENTATONIC_MIN) * octave_range * 2
    idx = int((v + 1) / 2 * span)
    idx = max(0, min(span - 1, idx))
    octave_offset = (idx // len(SCALE_PENTATONIC_MIN)) - octave_range
    degree = SCALE_PENTATONIC_MIN[idx % len(SCALE_PENTATONIC_MIN)]
    return root_midi + degree + 12 * octave_offset


def midi_to_hz(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def generate_events(n_notes, root_midi, octave_range, step_size,
                     note_dur_min, note_dur_max, gap_min, gap_max):
    walk = drunken_walk(n_notes, step_size=step_size, bound=1.0)
    events = []
    for v in walk:
        midi_note = walk_value_to_midi(v, root_midi, octave_range)
        freq = midi_to_hz(midi_note)
        dur = random.uniform(note_dur_min, note_dur_max)
        gap = random.uniform(gap_min, gap_max)
        events.append((freq, dur, gap))
    return events


# ======================= SINTESI "HANDPAN" =======================
TIMBRES = {
    "A": [
        (1.000, 1.00, 0.90),
        (1.006, 0.85, 0.95),
        (2.000, 0.30, 1.60),
        (2.756, 0.16, 2.30),
        (4.000, 0.07, 3.40),
    ],
    "B": [
        (1.000, 1.00, 0.75),
        (1.009, 0.80, 0.80),
        (2.000, 0.26, 1.30),
        (3.000, 0.12, 2.00),
        (4.500, 0.05, 3.00),
    ],
}


def handpan_partials(freq, duration_s, timbre="A", sample_rate=SAMPLE_RATE):
    n_samples = int(sample_rate * duration_s)
    t = np.arange(n_samples) / sample_rate

    out = np.zeros(n_samples)
    for ratio, amp, decay in TIMBRES[timbre]:
        out += amp * np.sin(2 * np.pi * freq * ratio * t) * np.exp(-decay * t)

    strike_len = int(0.01 * sample_rate)
    if strike_len > 0:
        strike = np.random.uniform(-1, 1, strike_len)
        kernel = np.ones(9) / 9.0
        strike = np.convolve(strike, kernel, mode='same')
        strike *= np.linspace(1, 0, strike_len) ** 2
        out[:strike_len] += strike * 0.25

    attack_n = int(0.006 * sample_rate)
    if attack_n > 0:
        out[:attack_n] *= np.linspace(0, 1, attack_n)

    return out


def soften(signal, a=0.12):
    b = np.array([1.0 - a])
    aa = np.array([1.0, -a])
    return _lfilter(b, aa, signal).astype(signal.dtype)


def handpan_voice(freq, duration_s, timbre="A"):
    return soften(handpan_partials(freq, duration_s, timbre=timbre), a=0.12)


def pan_gains(p):
    theta = p * (np.pi / 2)
    return np.cos(theta), np.sin(theta)


# ======================= EFFETTI: DELAY + RIVERBERO =======================
def apply_delay(signal, sample_rate=SAMPLE_RATE, delay_s=DELAY_TIME_S,
                 feedback=DELAY_FEEDBACK, wet=DELAY_WET):
    delay_samples = int(sample_rate * delay_s)
    out = np.pad(np.copy(signal), (0, delay_samples * 6))
    wet_signal = np.zeros_like(out)
    buf = np.zeros_like(out)
    buf[:len(signal)] = signal
    for _ in range(6):
        shifted = np.roll(buf, delay_samples)
        shifted[:delay_samples] = 0
        wet_signal += shifted * feedback
        buf = shifted * feedback
        feedback *= DELAY_FEEDBACK
    return out * (1 - wet) + wet_signal * wet


def comb_filter(signal, delay_samples, feedback):
    out = np.zeros_like(signal)
    buf = np.zeros(delay_samples)
    idx = 0
    for i in range(len(signal)):
        delayed = buf[idx]
        out[i] = signal[i] + delayed * feedback
        buf[idx] = out[i]
        idx = (idx + 1) % delay_samples
    return out


def allpass_filter(signal, delay_samples, gain):
    out = np.zeros_like(signal)
    buf = np.zeros(delay_samples)
    idx = 0
    for i in range(len(signal)):
        delayed = buf[idx]
        out[i] = -gain * signal[i] + delayed
        buf[idx] = signal[i] + gain * out[i]
        idx = (idx + 1) % delay_samples
    return out


def apply_reverb(signal, sample_rate=SAMPLE_RATE, wet=REVERB_WET):
    combs = np.zeros_like(signal)
    for ms in COMB_DELAYS_MS:
        d = max(1, int(sample_rate * ms / 1000.0))
        combs = combs + comb_filter(signal, d, COMB_FEEDBACK)
    combs /= len(COMB_DELAYS_MS)

    out = combs
    for ms in ALLPASS_DELAYS_MS:
        d = max(1, int(sample_rate * ms / 1000.0))
        out = allpass_filter(out, d, ALLPASS_GAIN)

    n = min(len(signal), len(out))
    return signal[:n] * (1 - wet) + out[:n] * wet


# ======================= GENERAZIONE (usata sia da "loop" che da "render") =======================
def render_voice_to_mono(duration_s, voice_cfg):
    total_samples = int(SAMPLE_RATE * duration_s)
    master = np.zeros(total_samples + SAMPLE_RATE * 4)

    t = 0.0
    while t < duration_s:
        events = generate_events(
            N_NOTES_PER_BLOCK, voice_cfg["root_midi"], voice_cfg["octave_range"],
            voice_cfg["step_size"], voice_cfg["note_dur_min"], voice_cfg["note_dur_max"],
            voice_cfg["gap_min"], voice_cfg["gap_max"],
        )
        for freq, dur, gap in events:
            t += gap
            if t >= duration_s:
                break
            voice = handpan_voice(freq, dur, timbre=voice_cfg["timbre"])
            start = int(t * SAMPLE_RATE)
            end = start + len(voice)
            if end > len(master):
                voice = voice[: len(master) - start]
                end = len(master)
            master[start:end] += voice

    return master


def render_stereo(duration_s):
    m1 = render_voice_to_mono(duration_s, VOICE_HP1)
    m2 = render_voice_to_mono(duration_s, VOICE_HP2)
    n = min(len(m1), len(m2))
    m1, m2 = m1[:n], m2[:n]

    l1, r1 = pan_gains(VOICE_HP1["pan"])
    l2, r2 = pan_gains(VOICE_HP2["pan"])
    left = m1 * l1 + m2 * l2
    right = m1 * r1 + m2 * r2

    left = apply_reverb(apply_delay(left))
    right = apply_reverb(apply_delay(right))

    n2 = min(len(left), len(right))
    left, right = left[:n2], right[:n2]

    peak = max(np.max(np.abs(left)), np.max(np.abs(right))) + 1e-9
    left = left / peak * 0.9
    right = right / peak * 0.9

    return np.stack([left, right], axis=-1).astype(np.float32)


# ======================= MODALITA' "render": salva un file WAV =======================
def run_render(duration_s, path="handpan_etereo.wav"):
    stereo = render_stereo(duration_s)
    audio_i16 = (stereo * 32767).astype(np.int16)
    with wave.open(path, 'w') as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(audio_i16.tobytes())
    print(f"Salvato: {path}  ({duration_s:.0f} secondi, stereo, 2 handpan)")


# ======================= MODALITA' "loop": genera una volta, ascolta subito, in loop =======================
def run_loop(duration_s):
    sd = _ensure("sounddevice")
    print(f"Genero {duration_s:.0f} secondi di musica... un attimo.")
    stereo = render_stereo(duration_s)
    print("Pronto! In riproduzione, in loop, finche' non premi Ctrl+C.")
    # loop=True: la ripetizione la fa sounddevice da sola (non bloccante);
    # noi restiamo solo a controllare ogni tanto se arriva Ctrl+C.
    # (blocking=True, usato prima, non lasciava "respirare" Python abbastanza
    # spesso da accorgersi del Ctrl+C - per questo non si fermava)
    sd.play(stereo, SAMPLE_RATE, loop=True)
    try:
        while True:
            time.sleep(0.2)
    except KeyboardInterrupt:
        sd.stop()
        print("\nFermato.")


if __name__ == "__main__":
    if MODE == "render":
        run_render(DURATION_SECONDS)
    elif MODE == "loop":
        run_loop(DURATION_SECONDS)
    else:
        raise ValueError("MODE deve essere 'loop' oppure 'render'")
