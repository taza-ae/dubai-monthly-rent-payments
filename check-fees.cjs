const assert=require('node:assert/strict'),fs=require('node:fs')
const input=JSON.parse(fs.readFileSync('records.json','utf8'))
const logic=fs.readFileSync('logic.js','utf8')
assert(fs.readFileSync('explore.html','utf8').includes(logic.trim()))
const test=new Function('data','v','view','f',logic)
let checks=0
for(const rent of [25000,27123,90000,125073,499999,500000])for(let i=0;i<=100;i++)for(const share of [25,50,75,100])for(const months of [6,12])for(const basis of ['vat','dld']){
 const v={rent,share,months,basis,discount:i/10}
 const price=BigInt(rent)*BigInt(1000-i), covered=price*BigInt(share)
 const fee=covered*(basis==='vat'?200n:195n)
 const rounded=(n,d)=>Number((n<0n?-1n:1n)*(((n<0n?-n:n)*100n+d/2n)/d))/100
 test(input,v,(metrics,note,header,rows)=>{
  const row=rows[share/25-1]
  assert.equal(metrics[0][1],rounded(fee,1000000000n))
  assert.equal(metrics[1][1],rounded(covered,100000n*BigInt(months)))
  assert.equal(metrics[2][1],rounded(BigInt(rent)*1000000000n-price*1000000n-fee,1000000000n))
  assert.equal(row[1],rounded(price*100n-covered,100000n))
  assert.equal(row[2],metrics[0][1])
  assert.equal(row[3],rounded(price*1000000n+fee+177500000000n,1000000000n))
  assert.equal(row[4],metrics[2][1])
  if(rent===90000&&i===2&&share===50&&basis==='dld')assert.equal(row[4],-695.75)
  checks++
 },x=>x)
}
console.log(checks,'scenarios passed')
