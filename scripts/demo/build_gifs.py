import os
import glob
import subprocess

FFMPEG = 'C:/Users/BeboyPC/AppData/Local/Programs/Python/Python314/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe'
OUTPUT_DIR = 'docs/media/gifs'
os.makedirs(OUTPUT_DIR, exist_ok=True)

SCENES = [
    {
        'id': 'scene1-report',
        'dir': 'temp_recordings/scene1',
        'width': 360,
        'start': 1.5,
        'duration': 7.5,
        'fps': 12,
        'caption': 'WHAT: Rapid photo intake, GPS pin & Gemini AI triage.',
    },
    {
        'id': 'scene2-review-triage',
        'dir': 'temp_recordings/scene2',
        'width': 800,
        'start': 1.0,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Review queue triage, zoom lightbox & duplicate linking.',
    },
    {
        'id': 'scene3-review-dispatch',
        'dir': 'temp_recordings/scene3',
        'width': 800,
        'start': 1.0,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Priority Matrix scoring (0-5) eliminates bias & schedules crew.',
    },
    {
        'id': 'scene4-collector-tasks',
        'dir': 'temp_recordings/scene4',
        'width': 360,
        'start': 1.5,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Batch scale weighing (+1/+5/+10kg) & unmeasured toggle.',
    },
    {
        'id': 'scene5-collector-handover',
        'dir': 'temp_recordings/scene5',
        'width': 360,
        'start': 1.0,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Recycler handover & remaining custody balance (30kg - 24kg = 6kg).',
    },
    {
        'id': 'scene6-reviewer-confirm',
        'dir': 'temp_recordings/scene6',
        'width': 800,
        'start': 1.0,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Four-eyes audit: reviewer verifies scale receipt & closes task.',
    },
    {
        'id': 'scene7-dashboard',
        'dir': 'temp_recordings/scene7',
        'width': 800,
        'start': 1.0,
        'duration': 7.0,
        'fps': 12,
        'caption': 'WHAT: Auditable mass balance ledger, Recharts breakdown & JSON export.',
    },
    {
        'id': 'bonus-map',
        'dir': 'temp_recordings/bonus_map',
        'width': 800,
        'start': 1.0,
        'duration': 6.0,
        'fps': 12,
        'caption': 'WHAT: Geospatial flood hotspot tracking with color-coded status pins.',
    },
    {
        'id': 'bonus-rain-bank',
        'dir': 'temp_recordings/bonus_rain_bank',
        'width': 800,
        'start': 1.0,
        'duration': 6.0,
        'fps': 12,
        'caption': 'WHAT: Rain Bank harvesting simulator (Area x Rainfall x 0.85 efficiency).',
    },
    {
        'id': 'bonus-admin',
        'dir': 'temp_recordings/bonus_admin',
        'width': 800,
        'start': 1.0,
        'duration': 6.0,
        'fps': 12,
        'caption': 'WHAT: Role-based access control governance & municipal audit logs.',
    },
]

def make_scene_gif(item):
    pattern = os.path.join(item['dir'], '*.webm')
    matches = glob.glob(pattern)
    if not matches:
        print(f"Skipping {item['id']}: no webm found in {item['dir']}")
        return

    in_file = sorted(matches, key=os.path.getmtime, reverse=True)[0]
    out_file = os.path.join(OUTPUT_DIR, f"{item['id']}.gif")
    w = item['width']
    bar_h = 32 if w <= 400 else 38
    font_size = 12 if w <= 400 else 15
    y_text = 22 if w <= 400 else 25

    # Safe escaped filter string
    clean_caption = item['caption'].replace("'", "\\'").replace(":", "\\:")
    vf = (
        f"fps={item['fps']},"
        f"scale={w}:-1:flags=lanczos,"
        f"drawbox=y=ih-{bar_h}:color=black@0.85:width=iw:height={bar_h}:t=fill,"
        f"drawtext=fontfile='C\\:/Windows/Fonts/segoeui.ttf':text='{clean_caption}':fontcolor=white:fontsize={font_size}:x=(w-text_w)/2:y=h-{y_text},"
        f"split[s0][s1];[s0]palettegen=max_colors=128:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3"
    )

    cmd = [
        FFMPEG, '-y',
        '-ss', str(item['start']),
        '-t', str(item['duration']),
        '-i', in_file,
        '-vf', vf,
        out_file
    ]

    print(f"Generating GIF: {out_file} ({w}px wide, {item['duration']}s)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(out_file):
        size_kb = os.path.getsize(out_file) / 1024
        print(f"  -> Done! Size: {size_kb:.1f} KB")
    else:
        print(f"  -> Failed: {res.stderr[-400:]}")

def make_hero_gif():
    print("\n--- Generating Hero Fast-Forward GIF (hero-subai-loop.gif) ---")
    out_file = os.path.join(OUTPUT_DIR, "hero-subai-loop.gif")

    # We will pick 7 scene video clips, take a 2.5s slice from each, pad mobile to 800x500 with soft dark background, and concatenate
    slices = [
        ('temp_recordings/scene1', 2.0, 2.5),
        ('temp_recordings/scene2', 1.5, 2.5),
        ('temp_recordings/scene3', 1.5, 2.5),
        ('temp_recordings/scene4', 2.0, 2.5),
        ('temp_recordings/scene5', 1.5, 2.5),
        ('temp_recordings/scene6', 1.5, 2.5),
        ('temp_recordings/scene7', 1.5, 3.5),
    ]

    temp_parts = []
    for idx, (s_dir, start_t, dur) in enumerate(slices):
        matches = glob.glob(os.path.join(s_dir, '*.webm'))
        if not matches:
            continue
        in_webm = sorted(matches, key=os.path.getmtime, reverse=True)[0]
        part_mp4 = f"temp_recordings/hero_part_{idx}.mp4"
        # Scale to fit 800x500 letterboxed/pillarboxed
        vf_part = "scale=800:500:force_original_aspect_ratio=decrease,pad=800:500:(ow-iw)/2:(oh-ih)/2:color=0x0F172A,setsar=1"
        subprocess.run([
            FFMPEG, '-y', '-ss', str(start_t), '-t', str(dur), '-i', in_webm,
            '-vf', vf_part, '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '22',
            part_mp4
        ], capture_output=True)
        if os.path.exists(part_mp4):
            temp_parts.append(part_mp4)

    if temp_parts:
        list_file = 'temp_recordings/hero_concat.txt'
        with open(list_file, 'w') as f:
            for p in temp_parts:
                f.write(f"file '{os.path.abspath(p).replace(chr(92), '/')}'\n")

        hero_caption = "SubAI (TubigLoop)\\: From clogged drain to verified recycled plastic in CDO."
        vf_hero = (
            f"fps=12,"
            f"drawbox=y=ih-36:color=black@0.85:width=iw:height=36:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{hero_caption}':fontcolor=white:fontsize=15:x=(w-text_w)/2:y=h-24,"
            f"split[s0][s1];[s0]palettegen=max_colors=128:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3"
        )

        subprocess.run([
            FFMPEG, '-y', '-f', 'concat', '-safe', '0', '-i', list_file,
            '-vf', vf_hero, out_file
        ], capture_output=True)

        if os.path.exists(out_file):
            size_kb = os.path.getsize(out_file) / 1024
            print(f"  -> Done! Hero GIF size: {size_kb:.1f} KB ({size_kb/1024:.2f} MB)")

        # Cleanup parts
        for p in temp_parts:
            try: os.remove(p)
            except: pass
        try: os.remove(list_file)
        except: pass

def main():
    print("=== BUILDING ALL SCENE GIFS & HERO GIF ===")
    for sc in SCENES:
        make_scene_gif(sc)
    make_hero_gif()
    print("=== GIF GENERATION COMPLETE ===")

if __name__ == '__main__':
    main()
