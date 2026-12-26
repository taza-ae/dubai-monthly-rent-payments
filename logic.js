// Rents are entered in whole AED and discounts in tenths of a percent.
// Keep amounts as integer fractions until the last step. Round half a fils away from zero.
const rent=+v.rent, price1000=rent*(1000-Math.round(+v.discount*10)), bp=v.basis==='vat'?200:195
const money=(num,den)=>{
 const whole=Math.floor(Math.abs(num)/den), remainder=Math.abs(num)%den
 const cents=whole*100+Math.floor((remainder*100+den/2)/den)
 return f(cents===0?0:Math.sign(num)*cents/100)
}
const calc=p=>{
 const covered=price1000*p, fee=covered*bp
 const saving=(rent*1000-price1000)*1000000-fee
 return {fee:money(fee,1000000000),monthly:money(covered,100000*v.months),
  outside:money(price1000*(100-p),100000),total:money(price1000*1000000+fee+177500000000,1000000000),
  saving:money(saving,1000000000)}
}
const chosen=calc(+v.share), parity=money(rent*1000000,1000000+bp*v.share)
const defaults=data.filter(r=>r.percentile===50 && r.covered_pct===100)
const close=defaults.reduce((a,b)=>Math.abs(a.annual_rent_aed-rent)<=Math.abs(b.annual_rent_aed-rent)?a:b)
view([['Fees · AED',chosen.fee],['Monthly principal · AED',chosen.monthly],['Saving vs no fees · AED',chosen.saving]],
 'At this coverage share a rent of AED '+parity+' matches the fee-free comparison. Negative savings mean extra cost. Closest new-lease median in this study is AED '+f(close.annual_rent_aed)+' ('+close.size+'). Subject to landlord agreement, card capacity and bank approval. Each total includes AED 177.50 for Ejari. Monthly principal excludes fees.',
 ['Covered share','Rent outside plan','Plan fees','All rent + fees + Ejari','Saving · AED'],[25,50,75,100].map(p=>{const x=calc(p);return [p+'%',x.outside,x.fee,x.total,x.saving]}),v.share+'%')
