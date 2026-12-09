// R1 kazı ölçüleri: A-CAD'in kendi hesap çekirdeğini (index.html → kd-script-app.js → KC.r1Kazi) kullanır.
// Kullanım: node r1_hesap.js bina.json   ya da   node r1_hesap.js   (örnek: KT2-309/310)
// bina.json: {"ad":"KT2-309/310","Lu":14.1,"Lv":21.4,"TA":912.95,"V":362.70,
//   "sides":{"-u":null,"+u":null,"-v":{"gap":0.1,"earlier":true,"ta":913.75},"+v":{"gap":0.1,"earlier":true,"ta":912.45}}}
// Lu/Lv temel kenarları; sides: komşu yoksa ya da sonra kazılacaksa null; V = mükerrersiz kazı hacmi (NetCAD ya da tin_kazi.py).
const fs = require('fs'), path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', '..', '..', 'index.html'), 'utf8');
const app = html.match(/<script id="kd-script-app.js" type="text\/plain">([\s\S]*?)<\/script>/)[1];
const i = app.indexOf('const KC = (() => {'), j = app.indexOf('\n})();', i) + 6;
const KC = new Function(app.slice(i, j) + ';return KC;')();
const c = process.argv[2] ? JSON.parse(fs.readFileSync(process.argv[2], 'utf8')) :
  { ad: 'KT2-309/310', Lu: 14.1, Lv: 21.4, TA: 912.95, V: 362.70,
    sides: { '-u': null, '+u': null, '-v': { gap: 0.1, earlier: true, ta: 913.75 }, '+v': { gap: 0.1, earlier: true, ta: 912.45 } } };
const r = KC.r1Kazi(c, c.V), T = KC.hcalc(r.k, c.V), f = (v, d = 2) => v.toFixed(d).replace('.', ',');
console.log(c.ad + ' (taban ' + f(c.TA, 2) + ')');
for (const [k, o] of Object.entries(r.off)) console.log(`  ${k}: şev altı ${f(o.alt, 3)}  şev üstü ${f(o.ust, 3)}  (${o.tur})`);
console.log(`  Uzun kenar şev üstü ${f(T.UL)}  Kısa kenar şev üstü ${f(T.UK)}  Uzun kenar şev altı ${f(T.AL)}  Kısa kenar şev altı ${f(T.AK)}`);
console.log(`  Yükseklik ortalaması ${String(T.h).replace('.', ',')}  Üst Alan ${f(T.U, 3)}  Alt Alan ${f(T.A, 3)}  Kübaj ${f(T.V)} m³`);
