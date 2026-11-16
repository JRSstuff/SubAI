import os
import glob
import subprocess
from PIL import Image, ImageDraw, ImageFont

FFMPEG = 'C:/Users/BeboyPC/AppData/Local/Programs/Python/Python314/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe'
CARDS_DIR = 'temp_recordings/cards'
PARTS_DIR = 'temp_recordings/video_parts'
OUTPUT_VIDEO = 'docs/media/video/subai_demo_walkthrough.mp4'

os.makedirs(CARDS_DIR, exist_ok=True)
os.makedirs(PARTS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(OUTPUT_VIDEO), exist_ok=True)

# Fonts
FONT_BOLD_PATH = 'C:/Windows/Fonts/segoeuib.ttf'
FONT_REG_PATH = 'C:/Windows/Fonts/segoeui.ttf'
FONT_H1 = ImageFont.truetype(FONT_BOLD_PATH, 44)
FONT_H2 = ImageFont.truetype(FONT_BOLD_PATH, 32)
FONT_H3 = ImageFont.truetype(FONT_BOLD_PATH, 24)
FONT_BODY = ImageFont.truetype(FONT_REG_PATH, 21)
FONT_SMALL = ImageFont.truetype(FONT_REG_PATH, 17)

# Brand Palette
BG_DARK = (11, 17, 32)
BRAND_BLUE = (48, 175, 255)
BRAND_AQUA = (146, 238, 255)
BRAND_MINT = (216, 255, 197)
TEXT_WHITE = (248, 250, 252)
TEXT_MUTED = (148, 163, 184)
CARD_BG = (23, 33, 56)
CARD_BORDER = (51, 65, 85)

def create_intro_card():
    im = Image.new('RGB', (1920, 1080), color=BG_DARK)
    draw = ImageDraw.Draw(im)

    # Accent decorative gradient line at top
    draw.rectangle([0, 0, 1920, 6], fill=BRAND_BLUE)

    # Main Brand Header
    draw.text((120, 110), "🌊 SubAI (TubigLoop) — CDO Urban Drainage Engine", font=FONT_H1, fill=BRAND_BLUE)
    draw.text((120, 175), "From Clogged Drains to Verified Recycled Plastic in Cagayan de Oro City", font=FONT_H2, fill=TEXT_WHITE)

    # Problem Box
    draw.rounded_rectangle([120, 245, 1800, 430], radius=20, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((160, 275), "THE MONSOON FLOOD PROBLEM (Cagayan de Oro City)", font=FONT_H3, fill=BRAND_AQUA)
    problem_text = (
        "Flash floods in CDO (Lapasan, Carmen, Cogon, USTP Quad, Macasandig) happen within 30 to 60 minutes of heavy rain.\n"
        "The primary cause is clogged drainage culverts (PET bottles, sachets, silt, organic debris) — not missing civil infrastructure.\n"
        "Citizens lack actionable reporting channels, crews deploy blind, and cleared waste often returns to waterways."
    )
    draw.text((160, 318), problem_text, font=FONT_BODY, fill=TEXT_MUTED, spacing=8)

    # Core Philosophy Box
    draw.rounded_rectangle([120, 465, 1800, 770], radius=20, fill=(15, 23, 42), outline=BRAND_BLUE, width=3)
    draw.text((160, 495), "CORE OPERATING PHILOSOPHY", font=FONT_H3, fill=BRAND_MINT)
    quote_cebuano = (
        "\"Software ra atong product. Atong trabaho kay klarohon ang report, assignment ug evidence.\n"
        "Ang actual cleanup ug recycling kay sa participating personnel ug partners.\""
    )
    draw.text((160, 545), quote_cebuano, font=FONT_H2, fill=TEXT_WHITE, spacing=10)

    draw.line([160, 650, 1760, 650], fill=(51, 65, 85), width=2)

    quote_english = (
        "English: Our software coordinates information, assignments, and verified chain-of-custody evidence;\n"
        "physical handling and weighing are done by authorized sanitation personnel and certified recycling partners.\n"
        "SubAI is NOT a gamified app. It is an auditable municipal command & chain-of-custody engine."
    )
    draw.text((160, 670), quote_english, font=FONT_BODY, fill=TEXT_MUTED, spacing=6)

    # Bottom Pill Callout
    draw.rounded_rectangle([120, 810, 1800, 960], radius=16, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((160, 835), "RUNNING DEMO CASE: TL-2026-4821 • C.M. Recto Highway Box Culvert Inflow", font=FONT_H3, fill=BRAND_BLUE)
    draw.text((160, 880), "Following one blocked culvert from citizen phone photo to verified kilogram of recycled plastic at CDO MRF.", font=FONT_BODY, fill=TEXT_WHITE)

    path = os.path.join(CARDS_DIR, 'intro_card.png')
    im.save(path)
    return path

def create_outro_card():
    im = Image.new('RGB', (1920, 1080), color=BG_DARK)
    draw = ImageDraw.Draw(im)

    draw.rectangle([0, 0, 1920, 6], fill=BRAND_BLUE)

    draw.text((120, 110), "🌊 SubAI (TubigLoop) — Closed-Loop Circular Integrity", font=FONT_H1, fill=BRAND_BLUE)
    draw.text((120, 175), "From One Citizen Photo to a Verified Kilogram of Recycled Plastic", font=FONT_H2, fill=TEXT_WHITE)

    # Mass Balance Table Card
    draw.rounded_rectangle([120, 245, 1800, 560], radius=20, fill=CARD_BG, outline=BRAND_BLUE, width=3)
    draw.text((160, 275), "RECONCILED MASS BALANCE LEDGER (Case TL-2026-4821)", font=FONT_H3, fill=BRAND_MINT)

    col1 = "1. INTAKE & TRIAGE\n• Site: C.M. Recto Culvert\n• Ref: TL-2026-4821\n• Gemini 3.6 Flash Triage\n• Priority: 5/5 High (CEIW)\n• Assigned: Facilities Team 1"
    col2 = "2. FIELD RECOVERY\n• Weighed Mass: 30.0 kg PET\n• Flexible Packaging: 4.0 kg\n• Residual Waste: 4.0 kg\n• Dredged Silt: 2.0 kg\n• Before/After Photo Verified"
    col3 = "3. MRF HANDOVER\n• Recycler: CDO MRF Lapasan\n• Submitted: 30.0 kg PET\n• Accepted: 24.0 kg Clean\n• Custody Balance: 6.0 kg\n• Receipt #5192 Attached"
    col4 = "4. FOUR-EYES AUDIT\n• Reviewer Verified Receipt\n• Accepted Diverted: 24.0 kg\n• Held in Custody: 6.0 kg\n• Mass Balance Conserved\n• Work Order Closed"

    draw.text((160, 325), col1, font=FONT_BODY, fill=TEXT_WHITE, spacing=7)
    draw.text((580, 325), col2, font=FONT_BODY, fill=TEXT_WHITE, spacing=7)
    draw.text((1000, 325), col3, font=FONT_BODY, fill=TEXT_WHITE, spacing=7)
    draw.text((1420, 325), col4, font=FONT_BODY, fill=TEXT_WHITE, spacing=7)

    # Core Philosophy Box
    draw.rounded_rectangle([120, 595, 1800, 810], radius=20, fill=(15, 23, 42), outline=CARD_BORDER, width=2)
    draw.text((160, 625), "OPERATING PHILOSOPHY", font=FONT_H3, fill=BRAND_AQUA)
    draw.text((160, 665), "\"Software ra atong product. Atong trabaho kay klarohon ang report, assignment ug evidence.\nAng actual cleanup ug recycling kay sa participating personnel ug partners.\"", font=FONT_H3, fill=TEXT_WHITE, spacing=6)
    draw.text((160, 745), "Software coordinates information & chain-of-custody; sanitation crews & MRF recyclers perform physical handling.", font=FONT_BODY, fill=TEXT_MUTED)

    # Credits & Repo
    draw.rounded_rectangle([120, 840, 1800, 970], radius=16, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((160, 865), "USTP Team PewPew • University of Science and Technology of Southern Philippines (CDO)", font=FONT_H3, fill=BRAND_BLUE)
    draw.text((160, 910), "GitHub: github.com/JRSstuff/SubAI   •   Tech Stack: Next.js 16, React 19, Tailwind v4, Firestore, Gemini Vision, Leaflet", font=FONT_BODY, fill=TEXT_MUTED)

    path = os.path.join(CARDS_DIR, 'outro_card.png')
    im.save(path)
    return path

def create_mobile_side_card(title, case_id, bullets, out_name):
    im = Image.new('RGB', (1280, 844), color=BG_DARK)
    draw = ImageDraw.Draw(im)

    draw.rounded_rectangle([30, 20, 1250, 824], radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)

    draw.text((70, 60), title, font=FONT_H2, fill=BRAND_BLUE)
    draw.text((70, 115), f"Audit Case: {case_id} • C.M. Recto Box Culvert", font=FONT_H3, fill=BRAND_AQUA)
    draw.line([70, 165, 1210, 165], fill=(51, 65, 85), width=2)

    y = 200
    for heading, detail in bullets:
        draw.text((70, y), f"• {heading}", font=FONT_H3, fill=BRAND_MINT)
        draw.text((95, y + 36), detail, font=FONT_BODY, fill=TEXT_WHITE)
        y += 115

    path = os.path.join(CARDS_DIR, out_name)
    im.save(path)
    return path

def build_all_cards():
    print("Generating visual presentation cards...")
    create_intro_card()
    create_outro_card()

    create_mobile_side_card(
        "STEP 1: CITIZEN INTAKE & GEMINI MULTIMODAL AI",
        "TL-2026-4821",
        [
            ("Client-Side Canvas Compression (<300 KB)", "Downsamples image to 960x960 @ 0.72 JPEG to ensure upload during storm cellular drops."),
            ("One-Tap High-Accuracy GPS Auto-Pinning", "Direct navigator.geolocation locks 8.4858° N, 124.6565° E with OpenStreetMap reverse lookup."),
            ("Google Gemini 3.6 Flash Vision Classification", "Detects Culvert structure, PET bottles, flexible sachets, silt, and substantial severity."),
            ("Human-in-the-Loop Override & Verifiable Receipt", "Citizen verifies tags; system issues immutable reference TL-2026-4821 for citywide tracking."),
        ],
        'side_card_scene1.png'
    )

    create_mobile_side_card(
        "STEP 4: FIELD EXECUTION & BATCH SCALE WEIGHING",
        "TL-2026-4821",
        [
            ("Point-of-Recovery Category Segregation", "PET Bottles (30.0 kg), Flexible Packaging (4.0 kg), Residual (4.0 kg), and Silt (2.0 kg)."),
            ("Batch Weighing with Quick Increment Controls", "Crews log weights with +1/+5/+10kg buttons matching hanging scales."),
            ("Mandatory Before & After Photographic Proof", "Both initial blocked state and cleared drainage photos are stored for audit verification."),
            ("Honest Qualitative Unmeasured Toggle", "Remote ditches without scales log 0 numeric kg, preventing fake data from entering ledger."),
        ],
        'side_card_scene4.png'
    )

    create_mobile_side_card(
        "STEP 5: CERTIFIED RECYCLER HANDOVER",
        "TL-2026-4821",
        [
            ("Certified Handover to CDO MRF Lapasan", "Recovered plastics are routed directly to certified municipal recycling partner."),
            ("Submitted vs Accepted Weight Reconciliation", "30.0 kg submitted PET; 24.0 kg accepted clean bottles; 6.0 kg rejected contaminated."),
            ("Automatic Custody Balance Tracking", "Remaining 6.0 kg stays held in collector custody — never silently marked as recycled."),
            ("Digital Weigh Ticket & Receipt Upload", "Scale ticket #5192 photo attached to establish complete chain-of-custody evidence."),
        ],
        'side_card_scene5.png'
    )

def assemble_segments():
    print("\n=== ASSEMBLING 1080p VIDEO SEGMENTS ===")

    # 1. Intro Card Segment (0:00 - 0:15, 15s)
    print("Encoding Part 0: Intro Hook (15s)...")
    intro_img = os.path.join(CARDS_DIR, 'intro_card.png')
    part0_mp4 = os.path.join(PARTS_DIR, 'part0_intro.mp4')
    subprocess.run([
        FFMPEG, '-y', '-loop', '1', '-t', '15', '-i', intro_img,
        '-t', '15', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-r', '30',
        part0_mp4
    ], check=True, capture_output=True)

    def encode_desktop_scene(webm_dir, start_t, dur_t, step_label, what_text, why_text, out_mp4):
        matches = glob.glob(os.path.join(webm_dir, '*.webm'))
        in_webm = sorted(matches, key=os.path.getmtime, reverse=True)[0]

        clean_step = step_label.replace(":", "\\:").replace("'", "\\'")
        clean_what = what_text.replace(":", "\\:").replace("'", "\\'")
        clean_why = why_text.replace(":", "\\:").replace("'", "\\'")

        fc = (
            f"[0:v]scale=1536:840:force_original_aspect_ratio=decrease[fg];"
            f"color=c=0x0B1120:s=1920x1080:d={dur_t}[bg];"
            f"[bg][fg]overlay=(W-w)/2:84[v0];"
            f"[v0]drawbox=y=0:color=black@0.92:width=iw:height=74:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='🌊 SubAI CDO • {clean_step}':fontcolor=white:fontsize=24:x=36:y=24,"
            f"drawbox=x=1360:y=16:color=0x1E293B:width=520:height=42:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='Case ID\\: TL-2026-4821 • C.M. Recto Culvert':fontcolor=0x92EEFF:fontsize=17:x=1380:y=28,"
            f"drawbox=y=ih-140:color=black@0.92:width=iw:height=140:t=fill,"
            f"drawbox=y=ih-140:color=0x30AFFF:width=iw:height=3:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{clean_what}':fontcolor=white:fontsize=22:x=36:y=h-98,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeui.ttf':text='{clean_why}':fontcolor=0x92EEFF:fontsize=18:x=36:y=h-54"
        )

        subprocess.run([
            FFMPEG, '-y', '-ss', str(start_t), '-t', str(dur_t), '-i', in_webm,
            '-filter_complex', fc, '-t', str(dur_t), '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-r', '30',
            out_mp4
        ], check=True, capture_output=True)

    def encode_mobile_scene(webm_dir, start_t, dur_t, step_label, side_card_img, what_text, why_text, out_mp4):
        matches = glob.glob(os.path.join(webm_dir, '*.webm'))
        in_webm = sorted(matches, key=os.path.getmtime, reverse=True)[0]

        clean_step = step_label.replace(":", "\\:").replace("'", "\\'")
        clean_what = what_text.replace(":", "\\:").replace("'", "\\'")
        clean_why = why_text.replace(":", "\\:").replace("'", "\\'")

        fc = (
            f"[0:v]scale=380:822:force_original_aspect_ratio=decrease[mob];"
            f"[1:v]scale=1360:822[side];"
            f"color=c=0x0B1120:s=1920x1080:d={dur_t}[bg];"
            f"[bg][mob]overlay=60:84[v0];"
            f"[v0][side]overlay=480:84[v1];"
            f"[v1]drawbox=y=0:color=black@0.92:width=iw:height=74:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='🌊 SubAI CDO • {clean_step}':fontcolor=white:fontsize=24:x=36:y=24,"
            f"drawbox=x=1360:y=16:color=0x1E293B:width=520:height=42:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='Case ID\\: TL-2026-4821 • C.M. Recto Culvert':fontcolor=0x92EEFF:fontsize=17:x=1380:y=28,"
            f"drawbox=y=ih-140:color=black@0.92:width=iw:height=140:t=fill,"
            f"drawbox=y=ih-140:color=0x30AFFF:width=iw:height=3:t=fill,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeuib.ttf':text='{clean_what}':fontcolor=white:fontsize=22:x=36:y=h-98,"
            f"drawtext=fontfile='C\\:/Windows/Fonts/segoeui.ttf':text='{clean_why}':fontcolor=0x92EEFF:fontsize=18:x=36:y=h-54"
        )

        subprocess.run([
            FFMPEG, '-y', '-ss', str(start_t), '-t', str(dur_t), '-i', in_webm,
            '-loop', '1', '-t', str(dur_t), '-i', side_card_img,
            '-filter_complex', fc, '-t', str(dur_t), '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-r', '30',
            out_mp4
        ], check=True, capture_output=True)

    # 2. Step 1: Citizen Intake (/report, 23s)
    print("Encoding Part 1: Step 1 Citizen Intake (23s)...")
    encode_mobile_scene(
        'temp_recordings/scene1', 1.0, 23.0,
        "Step 1 of 7: Citizen Intake & Gemini AI Vision (/report)",
        os.path.join(CARDS_DIR, 'side_card_scene1.png'),
        "WHAT: Citizen photo capture, client compression (<300KB), GPS pin, Gemini AI classification & human review.",
        "WHY: Reporting must take under 15s during storms on weak networks; AI tags must never be an unchallengeable black box.",
        os.path.join(PARTS_DIR, 'part1_scene1.mp4')
    )

    # 3. Step 2: Reviewer Triage Queue (/review, 22s)
    print("Encoding Part 2: Step 2 Reviewer Triage Queue (22s)...")
    encode_desktop_scene(
        'temp_recordings/scene2', 1.0, 22.0,
        "Step 2 of 7: Reviewer Triage Queue & Lightbox (/review)",
        "WHAT: Triage queue filtering, high-res zoom lightbox inspection & duplicate report linking.",
        "WHY: Ten citizens photographing the same culvert must produce one work order, not ten redundant truck dispatches.",
        os.path.join(PARTS_DIR, 'part2_scene2.mp4')
    )

    # 4. Step 3: Priority Matrix & Dispatch (/review, 22s)
    print("Encoding Part 3: Step 3 Priority Matrix & Dispatch (22s)...")
    encode_desktop_scene(
        'temp_recordings/scene3', 1.0, 22.0,
        "Step 3 of 7: Objective Priority Matrix & Crew Dispatch (/review)",
        "WHAT: Priority Matrix scoring (0-5) calculates objective priority band (High) and schedules crew dispatch.",
        "WHY: Objective mathematical scoring removes favoritism and political bias from maintenance queue scheduling.",
        os.path.join(PARTS_DIR, 'part3_scene3.mp4')
    )

    # 5. Step 4: Collector Field Weighing (/tasks, 24s)
    print("Encoding Part 4: Step 4 Field Collection & Batch Weighing (24s)...")
    encode_mobile_scene(
        'temp_recordings/scene4', 1.0, 24.0,
        "Step 4 of 7: Field Collection & Batch Scale Weighing (/tasks)",
        os.path.join(CARDS_DIR, 'side_card_scene4.png'),
        "WHAT: Mobile field clearance with before/after photos, category batch scale weighing (+1/+5/+10kg) and unmeasured toggle.",
        "WHY: Segregation at the point of recovery makes clean PET recyclable; honest toggle means zero fake kg enter the ledger.",
        os.path.join(PARTS_DIR, 'part4_scene4.mp4')
    )

    # 6. Step 5: Recycler Handover (/tasks, 22s)
    print("Encoding Part 5: Step 5 Recycler Handover (22s)...")
    encode_mobile_scene(
        'temp_recordings/scene5', 1.0, 22.0,
        "Step 5 of 7: Certified Recycler Handover (/tasks)",
        os.path.join(CARDS_DIR, 'side_card_scene5.png'),
        "WHAT: Recipient facility handover logging with digital weigh ticket upload and dynamic custody balance tracking.",
        "WHY: Rejected material (30kg - 24kg = 6kg) stays tracked in collector custody — never silently booked as recycled.",
        os.path.join(PARTS_DIR, 'part5_scene5.mp4')
    )

    # 7. Step 6: Four-Eyes Handover Audit (/review, 20s)
    print("Encoding Part 6: Step 6 Four-Eyes Audit & Task Close (20s)...")
    encode_desktop_scene(
        'temp_recordings/scene6', 1.0, 20.0,
        "Step 6 of 7: Four-Eyes Handover Audit & Task Close (/review)",
        "WHAT: Four-eyes audit: municipal reviewer inspects scale receipt, confirms accepted weight, and closes task.",
        "WHY: A field collector cannot approve their own recycling claim; four-eyes audit enforces municipal governance.",
        os.path.join(PARTS_DIR, 'part6_scene6.mp4')
    )

    # 8. Step 7: Reconciled Dashboard (/dashboard, 20s)
    print("Encoding Part 7: Step 7 Operations & Mass Balance Dashboard (20s)...")
    encode_desktop_scene(
        'temp_recordings/scene7', 1.0, 20.0,
        "Step 7 of 7: Operations & Reconciled Mass Balance Dashboard (/dashboard)",
        "WHAT: Real-time mathematical mass balance ledger, Recharts breakdown & one-click JSON telemetry export.",
        "WHY: Every gram is mathematically conserved across the entire city loop, eliminating greenwashing and phantom metrics.",
        os.path.join(PARTS_DIR, 'part7_scene7.mp4')
    )

    # 9. Bonus Modules (GIS Map, Rain Bank, Admin, 20s)
    print("Encoding Part 8: Bonus Companion Modules (20s)...")
    encode_desktop_scene(
        'temp_recordings/bonus_map', 1.0, 20.0,
        "Bonus Modules: GIS Hotspot Map, Rain Bank Harvesting & RBAC Security",
        "WHAT: Interactive GIS drainage hotspot tracking, Rain Bank stormwater retention modeling, and RBAC governance.",
        "WHY: Comprehensive municipal resilience pairing flood hazard GIS mapping with rooftop retention diversion.",
        os.path.join(PARTS_DIR, 'part8_bonus.mp4')
    )

    # 10. Outro Card Segment (3:08 - 3:20, 12s)
    print("Encoding Part 9: Outro Takeaway (12s)...")
    outro_img = os.path.join(CARDS_DIR, 'outro_card.png')
    part9_mp4 = os.path.join(PARTS_DIR, 'part9_outro.mp4')
    subprocess.run([
        FFMPEG, '-y', '-loop', '1', '-t', '12', '-i', outro_img,
        '-t', '12', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-r', '30',
        part9_mp4
    ], check=True, capture_output=True)

    # Concatenate all 10 video parts and mux master voiceover audio
    print("\n--- Muxing Video Segments & Master Voiceover Audio ---")
    concat_list = os.path.join(PARTS_DIR, 'parts_list.txt')
    part_files = [
        'part0_intro.mp4', 'part1_scene1.mp4', 'part2_scene2.mp4', 'part3_scene3.mp4',
        'part4_scene4.mp4', 'part5_scene5.mp4', 'part6_scene6.mp4', 'part7_scene7.mp4',
        'part8_bonus.mp4', 'part9_outro.mp4'
    ]

    with open(concat_list, 'w') as f:
        for pf in part_files:
            f.write(f"file '{os.path.abspath(os.path.join(PARTS_DIR, pf)).replace(chr(92), '/')}'\n")

    audio_file = os.path.abspath('temp_recordings/voiceover_full.wav')

    # Final encode to H.264 MP4 with AAC audio
    final_cmd = [
        FFMPEG, '-y',
        '-f', 'concat', '-safe', '0', '-i', concat_list,
        '-i', audio_file,
        '-t', '200',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
        '-c:a', 'aac', '-b:a', '192k',
        OUTPUT_VIDEO
    ]

    print(f"Rendering final demo video to {OUTPUT_VIDEO}...")
    res = subprocess.run(final_cmd, capture_output=True, text=True)
    if os.path.exists(OUTPUT_VIDEO):
        size_mb = os.path.getsize(OUTPUT_VIDEO) / (1024 * 1024)
        print(f"\nSUCCESS! Demo Video created: {OUTPUT_VIDEO}")
        print(f"Total Video Size: {size_mb:.2f} MB (Target: under 100 MB)")
    else:
        print(f"Error muxing video: {res.stderr[-600:]}")

def main():
    build_all_cards()
    assemble_segments()

if __name__ == '__main__':
    main()
