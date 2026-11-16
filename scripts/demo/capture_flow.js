const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const config = require('./config');

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function setupPage(ctx) {
  const page = await ctx.newPage();
  await page.addInitScript(() => {
    localStorage.setItem('subai_pwa_dismissed_at', '9999999999999');
    localStorage.setItem('subai_pwa_suppress', 'true');
    localStorage.setItem('subai_demo_ref', 'TL-2026-4821');
    window.__DEMO_REF__ = 'TL-2026-4821';
  });
  return page;
}

async function removeBanners(page) {
  await page.evaluate(() => {
    document.querySelectorAll('[data-pwa-banner], .pwa-install-banner').forEach((el) => el.remove());
    const prompts = document.querySelectorAll('*');
    for (const el of prompts) {
      if (el.textContent && el.textContent.includes('Install SubAI Application') && el.parentElement) {
        let container = el;
        while (container && !container.classList.contains('fixed')) {
          container = container.parentElement;
        }
        if (container) container.remove();
      }
    }
  }).catch(() => {});
}

async function setSession(ctx, role) {
  const user = {
    id: `uid-${role}`,
    username: `CDO ${role.charAt(0).toUpperCase() + role.slice(1)}`,
    email: `${role}@subai.ph`,
    role: role,
  };
  await ctx.addCookies([
    {
      name: 'subai_session',
      value: JSON.stringify(user),
      domain: 'localhost',
      path: '/',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    },
    {
      name: 'tubigloop_session',
      value: JSON.stringify(user),
      domain: 'localhost',
      path: '/',
      httpOnly: true,
      secure: false,
      sameSite: 'Lax',
    },
  ]);
}

async function runCapture() {
  console.log('=== STARTING SUB-AI DEMO CAPTURE PIPELINE ===');
  console.log('Browser:', config.browserExecutable);
  console.log('Reference Case:', config.caseRef);

  if (!fs.existsSync(config.dirs.screenshots)) fs.mkdirSync(config.dirs.screenshots, { recursive: true });
  if (!fs.existsSync(config.dirs.tempRecordings)) fs.mkdirSync(config.dirs.tempRecordings, { recursive: true });

  const browser = await chromium.launch({
    executablePath: config.browserExecutable,
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  // ─────────────────────────────────────────────────────────────
  // SCENE 1: Citizen Report (/report, Mobile Viewport: 390x844)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 1: /report (Citizen Intake, Mobile) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene1');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.mobile,
      isMobile: true,
      hasTouch: true,
      recordVideo: { dir: sceneRecDir, size: config.viewports.mobile },
      permissions: ['geolocation'],
      geolocation: { latitude: 8.4858, longitude: 124.6565 },
    });
    await setSession(ctx, 'reporter');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/report`, { waitUntil: 'networkidle' });
    await wait(1200);
    await removeBanners(page);

    // 1. Upload photo of blocked culvert
    console.log('  -> Uploading evidence photo of blocked culvert...');
    const fileInput = await page.locator('input[type="file"]:not([capture])').first();
    await fileInput.setInputFiles(config.sampleImage);
    await wait(2000);

    // Wait for Gemini Vision classification to render
    console.log('  -> Waiting for Gemini AI multimodal analysis...');
    try {
      await page.waitForFunction(
        () => document.body.innerText.includes('AI Vision Analysis') || document.body.innerText.includes('Culvert') || document.body.innerText.includes('PET Bottles'),
        { timeout: 15000 }
      );
      console.log('  -> AI Analysis verified on page!');
    } catch {
      console.log('  -> AI card wait timeout, proceeding...');
    }
    await wait(1200);

    // 2. Select Current Location (One-tap GPS)
    console.log('  -> Tapping GPS location auto-detect...');
    const locateBtn = page.locator('button:has-text("Select Current Location"), button:has-text("Current Location")').first();
    if (await locateBtn.isVisible()) {
      await locateBtn.click();
      await wait(1500);
    }

    // 3. Human-in-the-loop: toggle category chip & adjust severity
    console.log('  -> Performing human-in-the-loop review on AI suggestions...');
    const petChip = page.locator('button:has-text("PET Bottles")').first();
    if (await petChip.isVisible()) {
      await petChip.click();
      await wait(400);
      await petChip.click();
    }

    // Scroll down smoothly
    await page.evaluate(() => window.scrollBy({ top: 380, behavior: 'smooth' }));
    await wait(800);

    // Select severity: Substantial
    const substantialBtn = page.locator('button:has-text("Substantial")').first();
    if (await substantialBtn.isVisible()) {
      await substantialBtn.click();
      await wait(500);
    }

    // Capture clean mobile screenshot before submission
    const preSubmitPath = path.join(config.dirs.screenshots, '01-report-mobile.png');
    await page.screenshot({ path: preSubmitPath });
    console.log('  -> Saved screenshot:', preSubmitPath);

    // 4. Submit Report
    console.log('  -> Submitting report to generate audit receipt...');
    const submitBtn = page.locator('button:has-text("Submit Drainage Report"), button:has-text("Submit Report")').first();
    if (await submitBtn.isVisible()) {
      await submitBtn.click();
      await wait(2800);
    }

    // Wait on celebration screen
    await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'smooth' }));
    await wait(1500);

    // Also capture desktop version of /report for gallery
    {
      const dPage = await browser.newPage({ viewport: config.viewports.desktop });
      await dPage.goto(`${config.baseUrl}/report`, { waitUntil: 'networkidle' });
      await wait(1200);
      await removeBanners(dPage);
      const dInput = await dPage.locator('input[type="file"]:not([capture])').first();
      await dInput.setInputFiles(config.sampleImage);
      await wait(2500);
      await dPage.screenshot({ path: path.join(config.dirs.screenshots, '01-report.png') });
      await dPage.close();
      console.log('  -> Saved desktop screenshot: 01-report.png');
    }

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 2: Reviewer Triage Queue (/review, Desktop Viewport: 1440x900)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 2: /review (Reviewer Triage Queue, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene2');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'reviewer');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/review`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    // 1. Switch tabs to demonstrate audit queue filtering
    console.log('  -> Clicking through queue filter tabs...');
    const tabs = ['Verified', 'Needs inspection', 'Rejected', 'Submitted'];
    for (const t of tabs) {
      const tabBtn = page.locator(`button:has-text("${t}")`).first();
      if (await tabBtn.isVisible()) {
        await tabBtn.click();
        await wait(800);
      }
    }

    // 2. Open photo in zoom lightbox using inspect button
    console.log('  -> Opening evidence photo in high-res zoom lightbox...');
    const inspectBtn = page.locator('button[title="Inspect Photo"], button:has-text("View")').first();
    if (await inspectBtn.isVisible()) {
      await inspectBtn.click({ force: true });
      await wait(1000);

      // Click Zoom In
      const zoomInBtn = page.locator('button:has-text("1.5x"), button:has-text("2x"), button[title*="Zoom In"]').first();
      if (await zoomInBtn.isVisible()) {
        await zoomInBtn.click();
        await wait(600);
      }

      // Close lightbox
      const closeBtn = page.locator('button:has-text("Close")').first();
      if (await closeBtn.isVisible()) {
        await closeBtn.click();
        await wait(600);
      } else {
        await page.keyboard.press('Escape');
        await wait(600);
      }
    }

    // 3. Save Screenshot of Review Triage Queue
    const s2Path = path.join(config.dirs.screenshots, '02-review-triage.png');
    await page.screenshot({ path: s2Path });
    console.log('  -> Saved screenshot:', s2Path);

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 3: Reviewer Priority Matrix & Dispatch (/review modal)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 3: /review (Priority Matrix & Dispatch Modal) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene3');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'reviewer');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/review`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    // Click Triage on the first card
    console.log('  -> Opening Triage & Dispatch modal...');
    const triageBtn = page.locator('button:has-text("Triage")').first();
    if (await triageBtn.isVisible()) {
      await triageBtn.click();
      await wait(1200);

      // Adjust Obstruction slider to 3 & Disruption slider to 2
      console.log('  -> Setting Obstruction = 3, Disruption = 2 -> Score 5/5 High...');
      const sliders = await page.locator('input[type="range"]').all();
      if (sliders.length >= 2) {
        await sliders[0].fill('3');
        await wait(400);
        await sliders[1].fill('2');
        await wait(400);
      }

      // Select / verify assignee
      const selectCrew = page.locator('select').first();
      if (await selectCrew.isVisible()) {
        await selectCrew.selectOption('Facilities Operations Team 1');
      }

      // Set target date
      const dateInput = page.locator('input[type="date"]').first();
      if (await dateInput.isVisible()) {
        const tomorrow = new Date(Date.now() + 86400000).toISOString().split('T')[0];
        await dateInput.fill(tomorrow);
      }

      // Add review notes
      const notesInput = page.locator('textarea').first();
      if (await notesInput.isVisible()) {
        await notesInput.fill('Priority 5/5 High. Severe culvert choking at C.M. Recto inflow. Immediate extraction dispatched.');
      }

      await wait(1000);

      // Capture screenshot showing Priority Band (High 5/5) and crew dispatch
      const s3Path = path.join(config.dirs.screenshots, '03-review-dispatch.png');
      await page.screenshot({ path: s3Path });
      console.log('  -> Saved screenshot:', s3Path);

      // Confirm triage dispatch
      const confirmDispatchBtn = page.locator('button:has-text("Confirm Triage & Dispatch")').first();
      if (await confirmDispatchBtn.isVisible()) {
        await confirmDispatchBtn.click();
        await wait(2000);
      }
    }

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 4: Collector Task Clearance & Weighing (/tasks, Mobile)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 4: /tasks (Field Collector Weighing, Mobile) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene4');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.mobile,
      isMobile: true,
      hasTouch: true,
      recordVideo: { dir: sceneRecDir, size: config.viewports.mobile },
    });
    await setSession(ctx, 'collector');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/tasks`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    // Find our active task card and click "Weigh & Evidence"
    console.log('  -> Opening Weigh & Clearance modal...');
    const weighBtn = page.locator('button:has-text("Weigh & Evidence"), button:has-text("Weigh")').first();
    if (await weighBtn.isVisible()) {
      await weighBtn.click();
      await wait(1200);

      // Upload after clearance photo
      console.log('  -> Uploading after clearance photo...');
      const afterFileInput = page.locator('input[type="file"]:not([capture])').first();
      if (await afterFileInput.isVisible().catch(() => false)) {
        await afterFileInput.setInputFiles(config.clearedImage).catch(() => {});
      } else {
        const anyFileInput = page.locator('input[type="file"]').first();
        if (await anyFileInput.isVisible().catch(() => false)) {
          await anyFileInput.setInputFiles(config.clearedImage).catch(() => {});
        }
      }
      await wait(1000);

      // Add weights: PET Bottles = 30.0 kg, Flexible = 4.0 kg, Residual = 4.0 kg, Silt = 2.0 kg
      console.log('  -> Adding verified batch scale weights...');
      const numInputs = await page.locator('input[placeholder="0.0"]').all();
      if (numInputs.length >= 4) {
        await numInputs[0].fill('30.0');
        await wait(300);
        await numInputs[1].fill('4.0');
        await wait(300);
        await numInputs[2].fill('4.0');
        await wait(300);
        await numInputs[3].fill('2.0');
        await wait(300);
      }

      await wait(800);

      // Save mobile screenshot showing weighing modal
      const s4Path = path.join(config.dirs.screenshots, '04-tasks-mobile.png');
      await page.screenshot({ path: s4Path });
      console.log('  -> Saved screenshot:', s4Path);

      // Submit clearance
      const submitWeighBtn = page.locator('button[type="submit"]:has-text("Submit Collection"), button:has-text("Submit Collection")').first();
      if (await submitWeighBtn.isVisible()) {
        await submitWeighBtn.click();
        await wait(2500);
      }
    }

    // Also capture desktop version of /tasks
    {
      const dPage = await browser.newPage({ viewport: config.viewports.desktop });
      await dPage.goto(`${config.baseUrl}/tasks`, { waitUntil: 'networkidle' });
      await wait(1200);
      await removeBanners(dPage);
      await dPage.screenshot({ path: path.join(config.dirs.screenshots, '04-tasks.png') });
      await dPage.close();
      console.log('  -> Saved desktop screenshot: 04-tasks.png');
    }

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 5: Recycler Handover (/tasks Handover Modal, Mobile)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 5: /tasks (Recycler Handover Modal, Mobile) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene5');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.mobile,
      isMobile: true,
      hasTouch: true,
      recordVideo: { dir: sceneRecDir, size: config.viewports.mobile },
    });
    await setSession(ctx, 'collector');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/tasks`, { waitUntil: 'networkidle' });
    await wait(1200);
    await removeBanners(page);

    // Switch to Completed tab
    console.log('  -> Switching to Completed tab...');
    const compTab = page.locator('button:has-text("Completed")').first();
    if (await compTab.isVisible()) {
      await compTab.click();
      await wait(1000);
    }

    // Click Handover button
    console.log('  -> Opening Recycler Handover modal...');
    const handoverBtn = page.locator('button:has-text("Handover"), button:has-text("Hand Over")').first();
    if (await handoverBtn.isVisible()) {
      await handoverBtn.click();
      await wait(1000);

      // Enter submitted kg = 30.0, accepted kg = 24.0 (showing remaining balance 6.0 kg)
      console.log('  -> Entering accepted kg = 24.0 kg against 30.0 kg submitted...');
      const numInputs = await page.locator('input[type="number"]').all();
      if (numInputs.length >= 2) {
        await numInputs[0].fill('30.0');
        await wait(300);
        await numInputs[1].fill('24.0');
        await wait(600);
      }

      // Upload scale receipt photo
      const receiptInput = page.locator('input[type="file"]').first();
      if (await receiptInput.isVisible().catch(() => false)) {
        await receiptInput.setInputFiles(config.receiptImage).catch(() => {});
      }

      // Add notes
      const notesInput = page.locator('input[placeholder*="ticket"], input[placeholder*="receipt"], textarea').first();
      if (await notesInput.isVisible()) {
        await notesInput.fill('Weigh ticket #5192. 6.0 kg rejected due to heavy mud/labels. Retained in collector custody.');
      }

      await wait(1000);

      // Capture screenshot showing 6.0 kg Remaining Balance
      const s5Path = path.join(config.dirs.screenshots, '05-handover-mobile.png');
      await page.screenshot({ path: s5Path });
      console.log('  -> Saved screenshot:', s5Path);

      // Also capture desktop version of handover modal
      {
        const dCtx = await browser.newContext({ viewport: config.viewports.desktop });
        await setSession(dCtx, 'collector');
        const dPage = await setupPage(dCtx);
        await dPage.goto(`${config.baseUrl}/tasks`, { waitUntil: 'networkidle' });
        await wait(1000);
        await removeBanners(dPage);
        const dCompTab = dPage.locator('button:has-text("Completed")').first();
        if (await dCompTab.isVisible()) {
          await dCompTab.click();
          await wait(800);
        }
        const dHandBtn = dPage.locator('button:has-text("Handover"), button:has-text("Hand Over")').first();
        if (await dHandBtn.isVisible()) {
          await dHandBtn.click();
          await wait(800);
          const dNums = await dPage.locator('input[type="number"]').all();
          if (dNums.length >= 2) {
            await dNums[0].fill('30.0');
            await dNums[1].fill('24.0');
          }
          await wait(600);
          await dPage.screenshot({ path: path.join(config.dirs.screenshots, '05-handover.png') });
          console.log('  -> Saved desktop screenshot: 05-handover.png');
        }
        await dCtx.close();
      }

      // Submit Handover
      const submitHandoverBtn = page.locator('button[type="submit"]:has-text("Submit Recipient Handover"), button:has-text("Submit Recipient Handover")').first();
      if (await submitHandoverBtn.isVisible()) {
        await submitHandoverBtn.click();
        await wait(2200);
      }
    }

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 6: Reviewer Handovers Tab & Task Close (/review, Desktop)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 6: /review (Reviewer Handovers & Four-Eyes Audit, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene6');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'reviewer');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/review`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    // Switch to Handovers (Step 6) tab
    console.log('  -> Switching to Handovers (Step 6) tab...');
    const handoversTab = page.locator('button:has-text("Handovers")').first();
    if (await handoversTab.isVisible()) {
      await handoversTab.click();
      await wait(1200);

      // Confirm handover button
      const confirmBtn = page.locator('button:has-text("Confirm Handover")').first();
      if (await confirmBtn.isVisible()) {
        console.log('  -> Confirming recycler accepted weight (Four-Eyes principle)...');
        await confirmBtn.click();
        await wait(1500);
      }

      // Close task button
      const closeTaskBtn = page.locator('button:has-text("Close Task")').first();
      if (await closeTaskBtn.isVisible()) {
        console.log('  -> Closing completed task with verified disposition...');
        await closeTaskBtn.click();
        await wait(1500);
      }

      // Capture screenshot
      const s6Path = path.join(config.dirs.screenshots, '06-review-handover-confirm.png');
      await page.screenshot({ path: s6Path });
      console.log('  -> Saved screenshot:', s6Path);
    }

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // SCENE 7: Operations & Mass Balance Dashboard (/dashboard, Desktop)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- SCENE 7: /dashboard (Reconciled Mass Balance, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'scene7');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'admin');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/dashboard`, { waitUntil: 'networkidle' });
    await wait(1800);
    await removeBanners(page);

    // Toggle Grand Plan Demo and Live Pilot
    console.log('  -> Demonstrating Demo vs Live Pilot toggle...');
    const demoBtn = page.locator('button:has-text("Grand Plan Demo")').first();
    if (await demoBtn.isVisible()) {
      await demoBtn.click();
      await wait(1500);
    }

    const liveBtn = page.locator('button:has-text("Live Pilot")').first();
    if (await liveBtn.isVisible()) {
      await liveBtn.click();
      await wait(1500);
    }

    // Scroll to show mass balance equation and breakdown
    await page.evaluate(() => window.scrollBy({ top: 220, behavior: 'smooth' }));
    await wait(1200);

    // Click Export
    console.log('  -> Triggering JSON audit export...');
    const exportBtn = page.locator('button:has-text("Export")').first();
    if (await exportBtn.isVisible()) {
      await exportBtn.click();
      await wait(1000);
    }

    // Capture clean full-viewport screenshot
    await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'smooth' }));
    await wait(800);
    const s7Path = path.join(config.dirs.screenshots, '07-dashboard.png');
    await page.screenshot({ path: s7Path });
    console.log('  -> Saved screenshot:', s7Path);

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // BONUS SCENE 1: GIS Map (/map, Desktop)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- BONUS 1: /map (GIS Hotspot Map, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'bonus_map');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'reviewer');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/map`, { waitUntil: 'networkidle' });
    await wait(2200);
    await removeBanners(page);

    // Click marker or switch view mode
    const listModeBtn = page.locator('button:has-text("List View"), button[title*="List"]').first();
    if (await listModeBtn.isVisible()) {
      await listModeBtn.click();
      await wait(1000);
      const mapModeBtn = page.locator('button:has-text("Map View"), button[title*="Map"]').first();
      if (await mapModeBtn.isVisible()) {
        await mapModeBtn.click();
        await wait(1000);
      }
    }

    const s8Path = path.join(config.dirs.screenshots, '08-map.png');
    await page.screenshot({ path: s8Path });
    console.log('  -> Saved screenshot:', s8Path);

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // BONUS SCENE 2: Rain Bank Harvesting Calculator (/rain-bank, Desktop)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- BONUS 2: /rain-bank (Stormwater Harvesting, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'bonus_rain_bank');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'admin');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/rain-bank`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    // Click roof preset & rain preset
    const engPreset = page.locator('button:has-text("Engineering Bldg 1"), button:has-text("750 m²")').first();
    if (await engPreset.isVisible()) {
      await engPreset.click();
      await wait(600);
    }

    const modRain = page.locator('button:has-text("Moderate Rain"), button:has-text("20 mm")').first();
    if (await modRain.isVisible()) {
      await modRain.click();
      await wait(600);
    }

    await page.evaluate(() => window.scrollBy({ top: 150, behavior: 'smooth' }));
    await wait(1000);

    const s9Path = path.join(config.dirs.screenshots, '09-rain-bank.png');
    await page.screenshot({ path: s9Path });
    console.log('  -> Saved screenshot:', s9Path);

    await ctx.close();
  }

  // ─────────────────────────────────────────────────────────────
  // BONUS SCENE 3: Admin & RBAC Security (/admin, Desktop)
  // ─────────────────────────────────────────────────────────────
  console.log('\n--- BONUS 3: /admin (RBAC & Audit Governance, Desktop) ---');
  {
    const sceneRecDir = path.join(config.dirs.tempRecordings, 'bonus_admin');
    if (!fs.existsSync(sceneRecDir)) fs.mkdirSync(sceneRecDir, { recursive: true });

    const ctx = await browser.newContext({
      viewport: config.viewports.desktop,
      recordVideo: { dir: sceneRecDir, size: config.viewports.desktop },
    });
    await setSession(ctx, 'admin');

    const page = await setupPage(ctx);
    await page.goto(`${config.baseUrl}/admin`, { waitUntil: 'networkidle' });
    await wait(1500);
    await removeBanners(page);

    await page.evaluate(() => window.scrollBy({ top: 180, behavior: 'smooth' }));
    await wait(1000);

    const s10Path = path.join(config.dirs.screenshots, '10-admin.png');
    await page.screenshot({ path: s10Path });
    console.log('  -> Saved screenshot:', s10Path);

    await ctx.close();
  }

  await browser.close();
  console.log('\n=== ALL SCENES & SCREENSHOTS CAPTURED SUCCESSFULLY! ===');
}

runCapture().catch((err) => {
  console.error('Fatal error during capture:', err);
  process.exit(1);
});
