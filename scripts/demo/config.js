const path = require('path');
const fs = require('fs');

function findBrowserExecutable() {
  const bravePath = 'C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe';
  if (fs.existsSync(bravePath)) return bravePath;

  const edgeCoreDir = 'C:\\Program Files (x86)\\Microsoft\\EdgeCore';
  if (fs.existsSync(edgeCoreDir)) {
    const subdirs = fs.readdirSync(edgeCoreDir);
    for (const subdir of subdirs) {
      const exe = path.join(edgeCoreDir, subdir, 'msedge.exe');
      if (fs.existsSync(exe)) return exe;
    }
  }

  const standardEdge = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  if (fs.existsSync(standardEdge)) return standardEdge;

  return null;
}

const ffmpegExe = 'C:\\Users\\BeboyPC\\AppData\\Local\\Programs\\Python\\Python314\\Lib\\site-packages\\imageio_ffmpeg\\binaries\\ffmpeg-win-x86_64-v7.1.exe';

module.exports = {
  baseUrl: 'http://localhost:3000',
  browserExecutable: findBrowserExecutable(),
  ffmpegExecutable: ffmpegExe,
  viewports: {
    desktop: { width: 1440, height: 900 },
    mobile: { width: 390, height: 844 },
  },
  dirs: {
    screenshots: path.resolve(__dirname, '..', '..', 'docs', 'media', 'screenshots'),
    gifs: path.resolve(__dirname, '..', '..', 'docs', 'media', 'gifs'),
    video: path.resolve(__dirname, '..', '..', 'docs', 'media', 'video'),
    tempRecordings: path.resolve(__dirname, '..', '..', 'temp_recordings'),
  },
  caseRef: 'TL-2026-4821',
  sampleImage: path.resolve(__dirname, '..', '..', 'image test', 'images (3).jpg'),
  clearedImage: path.resolve(__dirname, '..', '..', 'image test', 'images (4).jpg'),
  receiptImage: path.resolve(__dirname, '..', '..', 'image test', 'images (7).jpg'),
};
