// Spouští interní kalkulačku DIP vs DPS (nastroje/dip-dps-kalkulacka.html) z příkazové řádky.
// Použití: node nastroje/dip-dps-kalkulacka.js '{"age":42,"horizon":18,"monthly":1700,"dpsRet":9.8,"dipRet":10.0}'
// Parametry = klíče stavu S v kalkulačce: monthly, horizon, age, income (zamestnanec|osvc|bez), empOn, empAmt,
// empDest (dps|dip|volba), dpsRet, dipRet (% p.a.), split (% vkladu do DIP ve scénáři Kombinace),
// dpsNet (čistý výnos DPS po poplatcích fondu, % p.a.; dopočte hrubý dpsRet), dpsFund, newRules, reinv, taxout.
// Výstup: celkový přínos a složení pro scénáře Vše DIP / Vše DPS / Kombinace.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, 'dip-dps-kalkulacka.html'), 'utf8');
let js = html.split('<script>')[1].split('</script>')[0].replace(/initSelects\(\);\s*bind\(\);\s*(bindExport\(\);\s*)?recalc\(\);\s*$/, '');
// Verze v4 sahá na window/document už při načtení → minimální atrapa DOM (výpočty ji nepoužívají).
const stub = () => new Proxy(function () {}, { get: (t, k) => (k === Symbol.toPrimitive ? () => '' : stub()), apply: () => stub(), set: () => true });
const { S, scenarios, DPS_FUNDS, DPS_NEW_FEE } = new Function('window', 'document', js + '\nreturn {S,scenarios,DPS_FUNDS,DPS_NEW_FEE};')(stub(), stub());
const o = JSON.parse(process.argv[2] || '{}');
Object.assign(S, { newRules: false }, o);
// dpsNet = čistý výnos DPS po poplatcích fondu (v4 počítá z hrubého výnosu dpsRet); dopočte se hrubý.
if (o.dpsNet != null) { const f = DPS_FUNDS.find(x => x.id === S.dpsFund); S.dpsRet = o.dpsNet + (S.newRules ? DPS_NEW_FEE : f.ret - f.net); }
const sc = scenarios(), f = n => Math.round(n).toLocaleString('cs-CZ');
for (const [k, n] of [['A', 'Vše do DIP'], ['B', 'Vše do DPS'], ['C', `Kombinace (${S.split} % DIP)`]]) {
  const d = sc[k];
  console.log(`${n}: ${f(d.totalBenefit)} Kč | vklady ${f(d.own)}, zaměstnavatel ${f(d.emp)}, stát ${f(d.state)}, daňová úspora ${f(d.refundInvested + d.refundCash)}`);
}
