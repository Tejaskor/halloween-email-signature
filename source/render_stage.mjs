import puppeteer from 'puppeteer-core';
import fs from 'node:fs';

const dir = process.cwd();
const FRAMES = Number(process.env.FRAMES || 64), LOOP = 8000, SCALE = 1.5;
fs.rmSync(`${dir}/sframes`, { recursive: true, force: true });
fs.mkdirSync(`${dir}/sframes`);
const browser = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
const page = await browser.newPage();
await page.setViewport({ width: 700, height: 250, deviceScaleFactor: SCALE });
await page.goto(`file://${dir}/stage.html`, { waitUntil: 'load' });
const el = await page.$('#art');
for (let i = 0; i < FRAMES; i++) {
  const t = (i * LOOP) / FRAMES;
  await page.evaluate((t) => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }); setT(t); }, t);
  await el.screenshot({ path: `${dir}/sframes/f${String(i).padStart(3, '0')}.png` });
}
await browser.close();
