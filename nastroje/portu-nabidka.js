// Ověří, jestli je instrument (podle ISIN, názvu nebo tickeru) v nabídce Portu
// (Brokerage / Portfolio podle vás), a vypíše název, ticker a výkonnost z webu portu.cz.
// Web se vykresluje JavaScriptem, proto se načítá v Chromiu přes Playwright.
// Použití: node nastroje/portu-nabidka.js IE00BKM4GZ66 "Erste" CZ0008019106 ...
//   -> pro každý dotaz vypíše nalezené instrumenty, nebo NENALEZENO.
// Poznámka: nalezený řádek je shoda s hledaným textem. U hledání podle ISIN ho ber jako shodu,
// u hledání podle názvu zkontroluj, že název opravdu odpovídá (může vrátit podobné instrumenty).
const { chromium } = require('/opt/node22/lib/node_modules/playwright');

(async () => {
  const dotazy = process.argv.slice(2);
  if (!dotazy.length) {
    console.error('Použití: node nastroje/portu-nabidka.js <ISIN|název|ticker> [...]');
    process.exit(2);
  }
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  try {
    const p = await b.newPage({ viewport: { width: 1400, height: 1000 } });
    await p.goto('https://www.portu.cz/investice/portfolio-podle-vas', { waitUntil: 'networkidle', timeout: 60000 });
    try { await p.click('text=Jen nezbytné', { timeout: 3000 }); } catch (e) { /* cookie lišta nemusí být */ }
    const vstup = p.locator('input[placeholder="Vyhledejte název"]');
    for (const q of dotazy) {
      await vstup.scrollIntoViewIfNeeded();
      await vstup.fill(q);
      await p.waitForTimeout(4000);
      const radky = await p.evaluate(() => {
        // tabulka s nabídkou instrumentů (na stránce je i jiná tabulka, např. ve formuláři)
        const tb = [...document.querySelectorAll('table')].find((x) => /Instrument/.test(x.innerText));
        if (!tb) return [];
        return [...tb.querySelectorAll('tbody tr')].map((tr) =>
          tr.innerText.split('\n').map((s) => s.trim()).filter(Boolean).join(' | '));
      });
      console.log(`##### ${q}`);
      console.log(radky.length ? radky.slice(0, 10).join('\n') : 'NENALEZENO');
    }
  } finally {
    await b.close();
  }
})();
