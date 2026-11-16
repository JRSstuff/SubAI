const { execSync } = require('child_process');
const path = require('path');

function run(cmd, desc) {
  console.log(`\n======================================================`);
  console.log(`>>> ${desc}`);
  console.log(`Command: ${cmd}`);
  console.log(`======================================================`);
  execSync(cmd, { stdio: 'inherit', cwd: path.resolve(__dirname, '..', '..') });
}

try {
  console.log('Starting SubAI Full Demo Package Pipeline...');
  run('node scripts/seed_demo_data.js', 'Step 1: Seeding CDO Demo Database');
  run('node scripts/demo/capture_flow.js', 'Step 2: Playwright Real Browser Capture Flow');
  run('python scripts/demo/build_gifs.py', 'Step 3: Generating Optimized Scene GIFs & Hero GIF');
  run('python scripts/demo/generate_voiceover.py', 'Step 4: Synthesizing Narration Audio Track');
  run('python scripts/demo/assemble_video.py', 'Step 5: Assembling 1080p MP4 Demo Walkthrough');

  console.log('\n======================================================');
  console.log('🎉 ALL DEMO MEDIA GENERATED SUCCESSFULLY!');
  console.log('Screenshots: docs/media/screenshots/');
  console.log('GIFs:        docs/media/gifs/');
  console.log('Video:       docs/media/video/subai_demo_walkthrough.mp4');
  console.log('======================================================\n');
} catch (err) {
  console.error('\nPipeline execution failed:', err.message);
  process.exit(1);
}
