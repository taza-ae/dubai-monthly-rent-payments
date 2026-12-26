const rent=+v.rent, price=rent*(1-v.discount/100), covered=price*v.share/100, rate=v.basis==='vat' ? .02 : .0195
const saving=rent-price-covered*rate, parity=rent/(1+rate*v.share/100)
const defaults=data.filter(r=>r.percentile===50 && r.covered_pct===100)
const close=defaults.reduce((a,b)=>Math.abs(a.annual_rent_aed-rent)<=Math.abs(b.annual_rent_aed-rent)?a:b)
view([['Fees · AED',f(covered*rate)],['Monthly principal · AED',f(covered/v.months)],['Saving vs no fees · AED',f(saving)]],
 'At this coverage share a rent of AED '+f(parity)+' matches the fee-free comparison. Negative savings mean extra cost. Closest new-lease median in this study is AED '+f(close.annual_rent_aed)+' ('+close.size+'). Subject to landlord agreement, card capacity and bank approval. Each total includes AED 177.50 for Ejari. Monthly principal excludes fees.',
 ['Covered share','Rent outside plan','Plan fees','All rent + fees + Ejari','Saving · AED'],[25,50,75,100].map(p=>[p+'%',f(price*(1-p/100)),f(price*p/100*rate),f(price*(1+p/100*rate)+177.5),f(rent-price*(1+p/100*rate))]),v.share+'%')
