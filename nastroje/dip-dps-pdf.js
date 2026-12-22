// Vyrenderuje kalkulačku DIP vs DPS (nastroje/dip-dps-kalkulacka.html) s vloženými hodnotami do PDF pro klienta.
// Použití: NODE_PATH=$(npm root -g) node nastroje/dip-dps-pdf.js '<json>' '<výstupní.pdf>'
// JSON: {"monthly":1700,"horizon":18,"age":42,"income":"zamestnanec","dpsFund":"conseq_akc","dipProf":"p10",
//        "dpsRet":9.8 (hrubý výnos DPS před poplatky fondu) nebo "dpsNet":6.33 (čistý),"dipRet":10.0,"dpsOwn":500,"empOn":false,"empAmt":0,"empDest":"dip","popis":"poznámka v reportu (předpoklady)","reformaPlati":false,"zdroje":"Zdroje výnosů: …"}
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
    // v4 staví tiskový report (#report) až při události beforeprint → popis předáme jako poznámku reportu
    // a úpravy textu děláme ve vlastním posluchači, který běží až po něm.
    if (o.popis) pendingReportOpts = { note: o.popis };
    window.addEventListener('beforeprint', () => {
      const rep = document.getElementById('report');
      // Změny DPS od 2027 nejsou (k 22. 12. 2026) schválené Senátem → nepsat je klientovi jako hotové. Po vyhlášení ve Sbírce dej "reformaPlati":true.
      if (!o.reformaPlati) rep.querySelectorAll('li').forEach((li) => {
        const t = li.textContent;
        if (/do 30 let|do 36 let/.test(t)) li.remove();
        else if (/^\s*Od 2027 poplatek/.test(t)) li.textContent = 'Připravovaný zákon počítá s poplatkem nejvýše 0,5 % ročně bez výkonnostní složky (zatím neschváleno Senátem).';
        else if (/Do konce roku 2026 poplatky/.test(t)) li.textContent = 'Dnes poplatky až 1 % + 15 % z výnosu, u dynamických fondů zhruba 2,2 p. b. ročně.';
      });
      const w = document.createTreeWalker(rep, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) n.nodeValue = n.nodeValue
        .replace(/(\d+)\.(\d{4,})\s?%/g, (m, a, b) => Math.round(parseFloat(a + '.' + b)) + ' %') // dlouhá desetinná čísla v podílu Kombinace
        .replace(/Zdroje výnosů:.*$/s, o.zdroje || 'Zdroje výnosů: penzijní společnost (klíčové informace fondu) a portu.cz.'); // výnosy dosazujeme z oficiálních zdrojů
    });
  }, o);
  await p.waitForTimeout(800);
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true, scale: 0.9 }); // okraje a patičku řídí @page v kalkulačce
  await b.close();
})();
