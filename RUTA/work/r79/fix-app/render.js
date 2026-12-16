const { chromium } = require('playwright');
const fs = require('fs');
const dir = process.argv[2], from = +process.argv[3], to = +process.argv[4];
const edges = JSON.parse(fs.readFileSync(dir + '/edges.json'));
const W = [["ЗАСТОСУНОК",5,23],["Я",25,27],["ВАЙБКОДИЛА",28,44],["МАЙЖЕ",47,61],["РІК,",64,78],["ЗВИЧАЙНО",81,96],
 ["З",100,102],["ПЕРЕРВАМИ,",105,119],["І",120,121],["В НЬОГО",124,126],["БУЛО",130,137],["ДЕКІЛЬКА",138,148],
 ["ВЕРСІЙ.",151,162],["І",166,172],["ПРО",176,178],["КОЖНУ",180,185]];
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + dir + '/index.html'); await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(300);
  fs.mkdirSync(dir + '/ov', { recursive: true });
  for (let f = from; f <= to; f++) {
    const e = edges[f]; const w = (W.find(x => f >= x[1] && f <= x[2]) || [''])[0];
    await pg.evaluate(([f, e, w]) => setFrame(f, e, w), [f, e, w]);
    await pg.screenshot({ path: `${dir}/ov/${String(624 + f).padStart(4, '0')}.png`, omitBackground: true });
  }
  await b.close();
})();
