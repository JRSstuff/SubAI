import os
import subprocess
import wave

VOICEOVER_SEGMENTS = [
    {
        'id': 'intro',
        'start': 0.0,
        'dur': 15.0,
        'text': "In Cagayan de Oro City, heavy rains cause drains to choke on plastic waste within 30 to 60 minutes, triggering flash floods across our streets. SubAI is an auditable municipal command engine connecting citizens, dispatchers, collectors, and recyclers to turn choked culverts into closed-loop recovery.",
    },
    {
        'id': 'scene1',
        'start': 15.0,
        'dur': 23.0,
        'text': "Step 1: Citizen Intake. A citizen spots a choked culvert on C.M. Recto Avenue. Capturing a photo in the mobile app, SubAI compresses the image under 300 kilobytes for weak storm cellular networks. One tap locks GPS coordinates. Google Gemini Vision scans the image, classifying the culvert and detecting PET bottles, sachets, and silt. The citizen confirms tags and receives verified receipt TL-2026-4821.",
    },
    {
        'id': 'scene2',
        'start': 38.0,
        'dur': 22.0,
        'text': "Step 2: Reviewer Triage Queue. Municipal dispatchers inspect the intake queue on their desktop portal. They open ticket TL-2026-4821 in the zoom lightbox to inspect debris density. When ten citizens photograph the same culvert bottleneck, dispatchers link duplicates directly to one master ticket, preventing redundant truck dispatches.",
    },
    {
        'id': 'scene3',
        'start': 60.0,
        'dur': 22.0,
        'text': "Step 3: Objective Priority Matrix and Crew Dispatch. Dispatchers set Obstruction severity and Disruption impact on a 0 to 5 scale. The score mathematically resolves to High priority five out of five. Dispatchers assign Facilities Operations Team One with a target completion date, eliminating political favoritism from maintenance scheduling.",
    },
    {
        'id': 'scene4',
        'start': 82.0,
        'dur': 24.0,
        'text': "Step 4: Field Execution and Batch Scale Weighing. Drainage crews access their mobile task board, open ticket TL-2026-4821, and upload photo proof of clearance. Using quick increment buttons, crews weigh segregated batches: thirty kilograms of PET bottles, four kilograms of flexible packaging, four kilograms of residual waste, and two kilograms of silt. Remote ditches use the honest unmeasured toggle.",
    },
    {
        'id': 'scene5',
        'start': 106.0,
        'dur': 22.0,
        'text': "Step 5: Certified Recycler Handover. Recovered plastics are delivered to the Barangay Lapasan Materials Recovery Facility. The recycler inspects the thirty-kilogram PET batch and accepts twenty-four kilograms of clean bottles. SubAI instantly calculates six kilograms remaining in collector custody. Crews upload the scale ticket, preventing waste leakage.",
    },
    {
        'id': 'scene6',
        'start': 128.0,
        'dur': 20.0,
        'text': "Step 6: Four-Eyes Handover Audit and Task Close. To prevent fraud, collectors cannot approve their own recycling claims. A municipal reviewer audits the scale receipt under the Handovers tab, validates accepted weight, confirms the transaction, and permanently closes task TL-2026-4821 with full disposition notes.",
    },
    {
        'id': 'scene7',
        'start': 148.0,
        'dur': 20.0,
        'text': "Step 7: Operations and Mass Balance Dashboard. Every kilogram is mathematically reconciled: Total Weighed Mass equals Accepted Recycled plus Custody Balance plus Residual and Silt. Officials analyze Recharts material breakdowns, toggle Live vs Demo data, and export full JSON audit telemetry with one click.",
    },
    {
        'id': 'bonus',
        'start': 168.0,
        'dur': 20.0,
        'text': "Beyond dispatch, SubAI provides three companion modules: First, an interactive GIS map color-coding drainage bottlenecks with accessible list view. Second, Rain Bank, calculating rooftop rainwater harvesting to divert runoff before it reaches streets. And third, administrative role-based access control.",
    },
    {
        'id': 'outro',
        'start': 188.0,
        'dur': 12.0,
        'text': "From one citizen photo of a clogged drain to a verified kilogram of recycled plastic—with auditable evidence at every step. Software ra atong product. Atong trabaho kay klarohon ang report, assignment ug evidence.",
    },
]

def synthesize_text_ps(text, out_wav):
    # Escape quotes for PowerShell
    clean_text = text.replace("'", "''").replace('"', '`"')
    ps_cmd = (
        f"Add-Type -AssemblyName System.Speech; "
        f"$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.SelectVoice('Microsoft Zira Desktop'); "
        f"$s.Rate = 1; "
        f"$s.SetOutputToWaveFile('{os.path.abspath(out_wav)}'); "
        f"$s.Speak('{clean_text}'); "
        f"$s.Dispose();"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True)

def build_full_audio():
    print("=== SYNTHESIZING VOICEOVER AUDIO TRACKS ===")
    os.makedirs("temp_recordings/audio", exist_ok=True)
    temp_wavs = []

    for seg in VOICEOVER_SEGMENTS:
        wav_path = f"temp_recordings/audio/{seg['id']}.wav"
        print(f"Synthesizing [{seg['id']}] ({seg['dur']}s)...")
        synthesize_text_ps(seg['text'], wav_path)
        temp_wavs.append((seg, wav_path))

    # Read audio properties from first segment
    sample_rate = 22050
    channels = 1
    sampwidth = 2

    with wave.open(temp_wavs[0][1], 'rb') as w:
        sample_rate = w.getframerate()
        channels = w.getnchannels()
        sampwidth = w.getsampwidth()

    total_duration_sec = 200.0
    total_frames = int(total_duration_sec * sample_rate)
    combined_frames = bytearray(total_frames * channels * sampwidth)

    for seg, wav_file in temp_wavs:
        start_frame = int(seg['start'] * sample_rate)
        with wave.open(wav_file, 'rb') as wf:
            data = wf.readframes(wf.getnframes())
            end_frame = min(total_frames, start_frame + wf.getnframes())
            bytes_to_copy = (end_frame - start_frame) * channels * sampwidth
            combined_frames[start_frame * channels * sampwidth : start_frame * channels * sampwidth + bytes_to_copy] = data[:bytes_to_copy]

    full_wav_path = "temp_recordings/voiceover_full.wav"
    with wave.open(full_wav_path, 'wb') as out_wf:
        out_wf.setnchannels(channels)
        out_wf.setsampwidth(sampwidth)
        out_wf.setframerate(sample_rate)
        out_wf.writeframes(combined_frames)

    print(f"  -> Successfully generated master voiceover track: {full_wav_path} ({total_duration_sec}s)")
    return full_wav_path

if __name__ == '__main__':
    build_full_audio()
