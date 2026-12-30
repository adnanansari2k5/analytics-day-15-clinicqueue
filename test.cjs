const fs=require('fs'),assert=require('assert/strict');
const rows=fs.readFileSync('results.csv','utf8').trim().split(/\r?\n/).slice(1);
const src=fs.readFileSync('ClinicQueue.html','utf8').split('<script>')[1].split('function show')[0];
const calcFn=Function(src+';return calc')();
assert.equal(rows.length,108);
for(const row of rows){
 const [k,i,slot,d,start,wait,end]=row.split(',').map(Number);
 assert.deepEqual(calcFn(k,false)[i-1],[slot,wait,end])
}
assert.equal(calcFn(8,true)[11][2],136);
console.log('108 visits and reverse-order finish verified')
