// Spouští interní kalkulačku DIP vs DPS (nastroje/dip-dps-kalkulacka.html) z příkazové řádky.
// Použití: node nastroje/dip-dps-kalkulacka.js '{"age":42,"horizon":18,"monthly":1700,"dpsRet":9.8,"dipRet":10.0}'
// Parametry = klíče stavu S v kalkulačce: monthly, horizon, age, income (zamestnanec|osvc|bez), empOn, empAmt,
// empDest (dps|dip|volba), dpsRet, dipRet (% p.a.), split (% vkladu do DIP ve scénáři Kombinace),
// dpsFee (0|0.5|1), dipFee (true|false), newRules, reinv, taxout.
// Výstup: celkový přínos a složení pro scénáře Vše DIP / Vše DPS / Kombinace.
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, 'dip-dps-kalkulacka.html'), 'utf8');
let js = html.split('<script>')[1].split('</script>')[0].replace(/initSelects\(\);\s*bind\(\);\s*recalc\(\);\s*$/, '');
const { S, scenarios } = new Function(js + '\nreturn {S,scenarios};')();
const o = JSON.parse(process.argv[2] || '{}');
Object.assign(S, { newRules: false }, o);
const sc = scenarios(), f = n => Math.round(n).toLocaleString('cs-CZ');
for (const [k, n] of [['A', 'Vše do DIP'], ['B', 'Vše do DPS'], ['C', `Kombinace (${S.split} % DIP)`]]) {
  const d = sc[k];
  console.log(`${n}: ${f(d.totalBenefit)} Kč | vklady ${f(d.own)}, zaměstnavatel ${f(d.emp)}, stát ${f(d.state)}, daňová úspora ${f(d.refundInvested + d.refundCash)}`);
}
