// Rubrikerna får samma id som på GitHub, så att länkarna i dokumenten når sina rubriker på båda ställena.
// Pandocs gfm_auto_identifiers ersätter emoji med deras namn, till exempel hammer_and_wrench, vilket GitHub inte gör.
// Bygget stänger därför av det, och rubriker med ett uttryckligt id i HTML behåller sitt id, som på GitHub. De id:na
// reserveras före de övriga, så att ingen annan rubrik får samma id, oavsett ordning.
// Texten blir id som i rubrikankare i .verktyg/gemensamt.py: gemener, bara bokstäver, tecken som kombineras, siffror,
// understreck, bindestreck och mellanslag, där mellanslag blir bindestreck. Dubbletter får -1, -2 och så vidare, och
// ett id som redan finns får nästa nummer, så att Del, Del och Del-1 blir del, del-1 och del-1-1.
// rubrikankare läser Markdown och räknar fotnotens etikett i stället för dess nummer, och dess dubblettnumrering
// hoppar inte över id som redan finns. Därför skiljer sig verktygen för ## Med not[^ref] och för rubriker som Del-1.
const entities={amp:'&',lt:'<',gt:'>',quot:'"',apos:"'",nbsp:'\u00a0'}
// Fotnotshänvisningens nummer räknas, som på GitHub, där rubrikens text slutar med den upphöjda siffran.
const text=html=>html.replace(/<[^>]*>/g,'').replace(/&(?:#x([\da-f]+)|#(\d+)|(\w+));/gi,(m,hex,dec,name)=>
  hex?String.fromCodePoint(parseInt(hex,16)):dec?String.fromCodePoint(+dec):entities[name]??m)

const slug=s=>s.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{Nd}\p{Pc}\- ]/gu,'').replaceAll(' ','-')

// HTML-kommentarer hoppas över, så att rubriker i dem varken får eller tar ett id.
export function rubrikId(html){
  const explicit=html.replace(/<!--[\s\S]*?-->/g,'').matchAll(/<h[1-6][^>]*?\sid\s*=\s*(?:"([^"]*)"|'([^']*)')/g)
  const count=new Map(Array.from(explicit,m=>[m[1]??m[2],0]))
  return html.replace(/<!--[\s\S]*?-->|<h([1-6])>([\s\S]*?)<\/h\1>/g,(match,level,inner)=>{
    if(!level)return match
    const base=slug(text(inner))
    let id=base
    while(count.has(id)){
      count.set(base,count.get(base)+1)
      id=base+'-'+count.get(base)
    }
    count.set(id,0)
    return `<h${level} id="${id}">${inner}</h${level}>`
  })
}
