import pretty_midi

midi = pretty_midi.PrettyMIDI(initial_tempo=68)

piano = pretty_midi.Instrument(program=0)
strings = pretty_midi.Instrument(program=48)

def add_note(inst, pitch, start, duration, velocity=80):
    inst.notes.append(pretty_midi.Note(
        velocity=velocity,
        pitch=pitch,
        start=start,
        end=start + duration
    ))

# =========================
# HARMONY (more emotional / suspended minor)
# =========================
chords = [
    [57, 60, 64, 67],  # A minor add9 (slightly bright sadness)
    [55, 58, 62, 65],  # G sus2 feel
    [53, 57, 60, 64],  # F major add9
    [52, 55, 59, 62],  # E minor add9
]

# =========================
# PIANO MELODY (sad, stepwise, lyrical)
# =========================
melody = [
    76, 74, 72, 71,
    72, 74, 71, 69,
    71, 72, 74, 72,
    71, 69, 67, 69
]

time = 0
note_len = 0.75

for i in range(len(melody)):
    pitch = melody[i]

    # slight emotional variation in velocity
    vel = 70 if i % 3 else 85

    add_note(piano, pitch, time, note_len, vel)

    # soft left-hand support (root movement)
    root = chords[i % len(chords)][0] - 12
    add_note(piano, root, time, note_len * 1.5, 60)

    time += note_len

# =========================
# STRINGS (slow emotional pad)
# =========================
time = 0
for i in range(len(chords)):
    chord = chords[i]

    for n in chord:
        add_note(strings, n, time, 3.0, 50)

    time += 2.0

# =========================
# ADD INSTRUMENTS
# =========================
midi.instruments.append(piano)
midi.instruments.append(strings)

midi.write("elegant_sad_inspired.mid")

print("Created: elegant_sad_inspired.mid")