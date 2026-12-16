// Vyrenderuje kalkulačku DIP vs DPS (nastroje/dip-dps-kalkulacka.html) s vloženými hodnotami do PDF pro klienta.
// Použití: NODE_PATH=$(npm root -g) node nastroje/dip-dps-pdf.js '<json>' '<výstupní.pdf>'
// JSON: {"monthly":1700,"horizon":18,"age":42,"income":"zamestnanec","dpsFund":"conseq_akc","dipProf":"p10",
//        "dpsRet":9.8 (hrubý výnos DPS před poplatky fondu) nebo "dpsNet":6.33 (čistý),"dipRet":10.0,"dpsOwn":500,"empOn":false,"empAmt":0,"empDest":"dip","popis":"text pod nadpisem"}
// dpsOwn = kolik z vkladu jde ve scénáři „Kombinace“ do DPS (zbytek do DIP). dpsFund: cs_kons|conseq_dl|cs_vyv|csob_vyv|conseq_akc|cs_dyn,
// dipProf: p1|p5|p10. Pokud kalkulačka na webu nemá váš fond, nastav dpsRet ručně (platí vždy hodnota dpsRet/dipRet).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const o = JSON.parse(process.argv[2] || '{}'), out = process.argv[3];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1250, height: 1000 }, locale: 'cs-CZ' });
  await p.goto('file://' + path.join(__dirname, 'dip-dps-kalkulacka.html'), { waitUntil: 'domcontentloaded', timeout: 30000 });
  await p.waitForTimeout(2000);
  await p.evaluate((o) => {
    const set = (id, v) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); };
    const tog = (id, on) => { const e = document.getElementById(id); if (e.checked !== on) { e.checked = on; e.dispatchEvent(new Event('change', { bubbles: true })); } };
    const seg = (id, v) => { const bt = document.querySelector(`#${id} button[data-v="${v}"]`); if (bt) bt.click(); };
    set('monthly', o.monthly); set('horizon', o.horizon); set('age', o.age);
    seg('income', o.income || 'zamestnanec'); tog('newRules', !!o.newRules);
    if (o.dpsFund) set('dpsFund', o.dpsFund); if (o.dipProf) set('dipProf', o.dipProf);
    const f = DPS_FUNDS.find(x => x.id === S.dpsFund);
    if (o.dpsNet != null) o.dpsRet = Math.round((o.dpsNet + (o.newRules ? DPS_NEW_FEE : f.ret - f.net)) * 100) / 100; // dpsNet = čistý výnos po poplatcích fondu
    set('dpsRet', o.dpsRet); set('dipRet', o.dipRet);
    tog('empOn', !!o.empOn);
    if (o.empOn) { set('empAmt', o.empAmt); seg('empDest', o.empDest || 'dip'); }
    const dipShare = Math.max(0, Math.min(100, 100 * (1 - (o.dpsOwn ?? o.monthly) / o.monthly))) - 0.01; // −0,01 p. b., aby DPS nespadlo kvůli zaokrouhlení pod 500 Kč (hranice státního příspěvku)
    S.split = dipShare; document.getElementById('split').value = Math.round(dipShare / 5) * 5;
    document.getElementById('splitDip').textContent = Math.round(dipShare); document.getElementById('splitDps').textContent = 100 - Math.round(dipShare);
    recalc();
    // štítek scénáře Kombinace: dlouhá desetinná čísla (kvůli posunu −0,01 p. b.) zaokrouhlit na celé procento
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) n.nodeValue = n.nodeValue.replace(/(\d+)\.(\d{4,})\s?%/g, (m, a, b) => Math.round(parseFloat(a + '.' + b)) + ' %');
    document.querySelector('details.acc').open = true;
    if (o.popis) document.querySelector('.hero h1').insertAdjacentHTML('afterend', `<p style="margin-top:6px;font-size:14px;color:#646464">${o.popis}</p>`);
  }, o);
  await p.waitForTimeout(800);
  await p.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: '10mm', bottom: '10mm', left: '8mm', right: '8mm' }, scale: 0.62 });
  await b.close();
})();
