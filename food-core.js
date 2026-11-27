/* Pure food calculations and parsers. No network or browser storage. */
(function(root){
 const keys=['kcal','protein','carbs','fat','sugar','fibre','saturated','salt'];
 const n=v=>{if(v===null||v===undefined||v==='')return null;const x=Number(String(v).replace(',','.'));return Number.isFinite(x)&&x>=0?x:null;};
 const round=v=>Math.round(v*10)/10;
 const empty=()=>Object.fromEntries(keys.map(k=>[k,null]));
 const multiply=(values,factor)=>Object.fromEntries(keys.map(k=>[k,n(values?.[k])===null?null:round(n(values[k])*factor)]));
 const total=rows=>Object.fromEntries(keys.map(k=>[k,rows.length&&rows.every(r=>n(r?.[k])!==null)?round(rows.reduce((sum,r)=>sum+n(r[k]),0)):null]));
 const convert=(product,amount,unit)=>{
  const basis=product?.basis==='ml'?'ml':'g',serving=product?.serving,pack=product?.package;
  let quantity=n(amount);if(quantity===null||quantity<=0)return null;
  if(unit==='serving'&&serving?.unit===basis)quantity*=n(serving.amount)??NaN;
  else if(unit==='piece'&&serving?.unit===basis)quantity*=n(serving.amount)??NaN;
  else if(unit==='package'&&pack?.unit===basis)quantity*=n(pack.amount)??NaN;
  else if(unit!==basis)return null;
  return Number.isFinite(quantity)?multiply(product.nutrients,quantity/100):null;
 };
 const units=product=>{const b=product?.basis==='ml'?'ml':'g',list=[b];if(product?.serving?.unit===b&&n(product.serving.amount)>0)list.push('serving','piece');if(product?.package?.unit===b&&n(product.package.amount)>0)list.push('package');return list;};
 const offProduct=p=>{
  if(!p||typeof p!=='object')return null;const z=p.nutriments||{},basis=p.nutrition_data_per==='100ml'||/\bml\b/i.test(p.quantity||'')&&!/\bg\b/i.test(p.quantity||'')?'ml':'g';
  const get=(...names)=>{for(const name of names){const value=n(z[name]);if(value!==null)return value;}return null;};
  let kcal=get('energy-kcal_100g','energy-kcal_100ml');if(kcal===null){const kj=get('energy-kj_100g','energy-kj_100ml','energy_100g');if(kj!==null)kcal=round(kj/4.184);}
  let salt=get('salt_100g','salt_100ml');if(salt===null){const sodium=get('sodium_100g','sodium_100ml');if(sodium!==null)salt=round(sodium*2.5);}
  const parseAmount=s=>{const m=String(s||'').match(/(\d+(?:[.,]\d+)?)\s*(kg|g|ml|l)\b/i);if(!m)return null;let amount=n(m[1]);let unit=m[2].toLowerCase();if(unit==='kg'){amount*=1000;unit='g';}if(unit==='l'){amount*=1000;unit='ml';}return {amount,unit};};
  return {id:'off-'+String(p.code||''),name:String(p.product_name||p.product_name_de||p.product_name_en||'Unknown product').slice(0,180),brand:String(p.brands||'').slice(0,120),barcode:String(p.code||''),image:String(p.image_front_small_url||p.image_url||'').startsWith('https://')?String(p.image_front_small_url||p.image_url):'',basis,nutrients:{kcal,protein:get('proteins_100g','proteins_100ml'),carbs:get('carbohydrates_100g','carbohydrates_100ml'),fat:get('fat_100g','fat_100ml'),sugar:get('sugars_100g','sugars_100ml'),fibre:get('fiber_100g','fiber_100ml'),saturated:get('saturated-fat_100g','saturated-fat_100ml'),salt},serving:parseAmount(p.serving_size),package:parseAmount(p.quantity),ingredients:String(p.ingredients_text||'').slice(0,1200),allergens:String(p.allergens||'').slice(0,500),source:'Open Food Facts',favorite:false};
 };
 function parseLabel(text){
  const raw=String(text||'').replace(/[\u00a0\u202f]/g,' '),lines=raw.split(/\r?\n/).map(s=>s.trim()).filter(Boolean),warnings=[];
  const servingMatch=raw.match(/(?:serving size|portion size|portionsgr[oö]ße|pro portion|per serving)\s*[: ]*([\d,.]+)\s*(g|ml)\b/i);
  const serving=servingMatch?{amount:n(servingMatch[1]),unit:servingMatch[2].toLowerCase()}:null;
  const header=raw.match(/(?:per|pro|je)\s*100\s*(g|ml)/i),basis=header?header[1].toLowerCase():(serving?.unit||'g');
  const perServing=!header&&/(?:per serving|pro portion|je portion)/i.test(raw);
  const bothHeader=lines.find(line=>/(?:per|pro|je)\s*100\s*(?:g|ml)/i.test(line)&&/(?:per serving|pro portion|je portion)/i.test(line));
  const columnIndex=bothHeader&&/(?:per serving|pro portion|je portion)/i.exec(bothHeader).index</(?:per|pro|je)\s*100\s*(?:g|ml)/i.exec(bothHeader).index?1:0;
  const data=empty(),labels={kcal:/(?:energy|energie|brennwert|calories|kalorien)/i,protein:/(?:protein|eiwei[ßb]|proteine)/i,carbs:/(?:carbohydrates?|kohlenhydrate|carbs)/i,fat:/(?:^|\b)(?:total\s+)?fat\b|\bfett\b/i,sugar:/(?:sugars?|zucker|davon\s+zucker)/i,fibre:/(?:fib(?:er|re)|ballaststoffe)/i,saturated:/(?:saturat|ges[aä]ttigt)/i,salt:/(?:\bsalt\b|\bsalz\b)/i};
  let sodium=null,energyKj=null;
  for(const line of lines){
   const field=line.match(/(?:saturat|ges[aä]ttigt)/i)?'saturated':Object.keys(labels).find(k=>labels[k].test(line));
   const isSodium=/(?:sodium|natrium)/i.test(line);if(!field&&!isSodium)continue;
   const noLabel=line.replace(/^[^\d<]+/,'').replace(/^[|:;\s]+/,'');
   const matches=[...noLabel.matchAll(/(<\s*)?(\d+(?:[.,]\d+)?)\s*(kcal|kj|mg|g)?\b/gi)];
   if(!matches.length)continue;
   const select=(unit)=>matches.find(m=>m[3]?.toLowerCase()===unit);
   if(field==='kcal'){
    const kc=matches.filter(m=>m[3]?.toLowerCase()==='kcal')[columnIndex],kj=matches.filter(m=>m[3]?.toLowerCase()==='kj')[columnIndex];if(kc)data.kcal=n(kc[2]);else if(kj)energyKj=n(kj[2]);else if(/calories|kalorien/i.test(line))data.kcal=n(matches[columnIndex]?.[2]);
    continue;
   }
   const grams=matches.filter(m=>['g','mg'].includes((m[3]||'').toLowerCase())),chosen=grams[columnIndex]||matches[columnIndex]||matches[0];
   let value=n(chosen[2]);if(value===null)continue;if(chosen[3]?.toLowerCase()==='mg')value/=1000;if(chosen[1])warnings.push('A “less than” value was read as an upper bound for '+(field||'sodium')+'.');
   if(isSodium&&!field)sodium=value;else if(field&&data[field]===null)data[field]=round(value);
  }
  if(data.kcal===null&&energyKj!==null){data.kcal=round(energyKj/4.184);warnings.push('Calories converted from kJ.');}
  if(data.salt===null&&sodium!==null){data.salt=round(sodium*2.5);warnings.push('Salt calculated from sodium × 2.5.');}
  return finishLabel(data,perServing,serving,basis,warnings);
 }
 function finishLabel(values,perServing,serving,basis,warnings){
  let data=values||empty();if(perServing){if(serving?.amount>0&&serving.unit===basis){data=multiply(data,100/serving.amount);warnings.push('Converted per-serving values to per 100 '+basis+'.');}else warnings.push('Serving amount is unknown; values remain per serving and must be confirmed.');}
  if(data.sugar!==null&&data.carbs!==null&&data.sugar>data.carbs+1)warnings.push('Sugar exceeds carbohydrates; check the label.');
  if(data.saturated!==null&&data.fat!==null&&data.saturated>data.fat+1)warnings.push('Saturated fat exceeds total fat; check the label.');
  for(const k of keys)if(data[k]!==null&&(data[k]<0||(k!=='kcal'&&data[k]>100)))warnings.push('Check '+k+': value is outside the usual per-100 range.');
  if(data.kcal===null&&data.protein===null&&data.carbs===null&&data.fat===null)warnings.push('No reliable nutrition values found. Enter them manually.');
  return {nutrients:data,basis,serving,perServing,confidence:warnings.length?'review':'normal',warnings};
 }
 function stats(entries,start,end){const days=[];for(let d=new Date(start+'T12:00:00');d<=new Date(end+'T12:00:00');d.setDate(d.getDate()+1)){const date=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-'),rows=entries.filter(e=>e.date===date);days.push({date,tracked:rows.length>0,nutrients:total(rows.map(e=>e.nutrients))});}const tracked=days.filter(d=>d.tracked),sum=total(tracked.map(d=>d.nutrients));return {days,trackedDays:tracked.length,total:sum,average:Object.fromEntries(keys.map(k=>[k,tracked.length&&sum[k]!==null?round(sum[k]/tracked.length):null]))};}
 const api={keys,n,round,empty,multiply,total,convert,units,offProduct,parseLabel,stats};
 root.FoodCore=api;if(typeof module!=='undefined'&&module.exports)module.exports=api;
})(typeof window!=='undefined'?window:globalThis);
