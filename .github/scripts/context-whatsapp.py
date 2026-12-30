from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit, parse_qsl, quote, unquote
from collections import Counter
from html import unescape, escape
from hashlib import sha256
from difflib import unified_diff
import re, json, argparse, xml.etree.ElementTree as ET

BRANDS = {
    'kaax': ('https://kaaxcreacion.com', 'Ka’ax Creación', {'529841361214','5219841361214'}),
    'ccm': ('https://cocinasintegralesamedida.com', 'Cocinas Integrales a Medida', {'529843092172'}),
}
LABELS = {
    'es': ('Sitio','Página','URL'), 'fr': ('Site','Page','URL'),
    'en': ('Website','Page','URL'), 'de': ('Website','Seite','URL'),
    'it': ('Sito','Pagina','URL'), 'pt': ('Site','Página','URL'),
    'ru': ('Сайт','Страница','URL')
}
INFO = {
    'es':'Hola, me gustaría recibir más información.',
    'fr':'Bonjour, je souhaiterais obtenir plus de renseignements.',
    'en':'Hello, I would like more information.',
    'de':'Guten Tag, ich hätte gerne weitere Informationen.',
    'it':'Buongiorno, vorrei ricevere maggiori informazioni.',
    'pt':'Olá, gostaria de receber mais informações.',
    'ru':'Здравствуйте! Хотел(а) бы получить дополнительную информацию.'
}
QUOTE = {
    'es':'Hola, me gustaría un presupuesto gratuito.',
    'fr':'Bonjour, je souhaiterais un devis gratuit.',
    'en':'Hello, I would like a free quote.',
    'de':'Guten Tag, ich möchte ein kostenloses Angebot.',
    'it':'Buongiorno, vorrei un preventivo gratuito.',
    'pt':'Olá, gostaria de um orçamento gratuito.',
    'ru':'Здравствуйте! Хотел(а) бы получить бесплатный расчёт стоимости.'
}
PHOTOS = {
    'es':'Hola, me gustaría enviar fotos de mi espacio para una simulación gratuita.',
    'fr':'Bonjour, je souhaiterais envoyer des photos de mon espace pour une simulation gratuite.',
    'en':'Hello, I would like to send photos of my space for a free simulation.',
    'de':'Guten Tag, ich möchte Fotos meines Raums für eine kostenlose Simulation senden.',
    'it':'Buongiorno, vorrei inviare foto del mio spazio per una simulazione gratuita.',
    'pt':'Olá, gostaria de enviar fotos do meu espaço para uma simulação gratuita.',
    'ru':'Здравствуйте! Хотел(а) бы отправить фотографии своего помещения для бесплатной визуализации.'
}
ZONE = {
    'es':'Hola, quisiera saber si trabajan en mi zona.',
    'fr':'Bonjour, je voudrais savoir si vous intervenez dans ma zone.',
    'en':'Hello, I would like to know whether you serve my area.',
    'de':'Guten Tag, ich möchte wissen, ob Sie in meiner Region tätig sind.',
    'it':'Buongiorno, vorrei sapere se lavorate nella mia zona.',
    'pt':'Olá, gostaria de saber se atendem na minha região.',
    'ru':'Здравствуйте! Хотел(а) бы узнать, работаете ли вы в моём районе.'
}
ZONE_QUOTE = {
    'es':'Hola, quisiera solicitar una cotización de una cocina a medida en {place}.',
    'fr':'Bonjour, je souhaiterais un devis pour une cuisine sur mesure à {place}.',
    'en':'Hello, I would like a quote for a custom kitchen in {place}.',
    'de':'Guten Tag, ich möchte ein Angebot für eine maßgefertigte Küche in {place}.',
    'it':'Buongiorno, vorrei un preventivo per una cucina su misura a {place}.',
    'pt':'Olá, gostaria de um orçamento para uma cozinha sob medida em {place}.',
    'ru':'Здравствуйте! Хотел(а) бы получить расчёт кухни на заказ в городе {place}.'
}
ES_QUOTE = {"Hola Ka'ax Creación, me gustaría un presupuesto gratuito.", "Hola Ka'ax Creación, me gustaría pedir un presupuesto gratuito."}
ES_PHOTOS = "Hola Ka'ax Creación, me gustaría enviar fotos de mi espacio para una simulación gratuita."
ES_ZONE = "Hola, quisiera saber si trabajan en mi zona."
RU_TRANSLIT = {
    "Zdravstvuyte, Ka'ax Creación, khochu besplatnuyu konsultatsiyu.":"Здравствуйте! Хотел(а) бы получить бесплатную консультацию.",
    "Zdravstvuyte, khochu rasschitat ROI mebeli na zakaz dlya moey nedvizhimosti":"Здравствуйте! Хотел(а) бы рассчитать окупаемость мебели на заказ для моей недвижимости.",
    "Zdravstvuyte, khochu obsuzdit mebel dlya arendnoy nedvizhimosti":"Здравствуйте! Хотел(а) бы обсудить мебель для сдаваемой в аренду недвижимости."
}
ALLOW_START = {'es':r'^(?:Hola|Buenos|Buenas)', 'en':r'^(?:Hello|Hi|I\b)', 'fr':r'^(?:Bonjour|Salut|Je\b)', 'de':r'^(?:Guten Tag|Hallo|Ich\b)', 'it':r'^(?:Buongiorno|Ciao|Salve|Vorrei)', 'pt':r'^(?:Olá|Ola|Bom dia|Gostaria)', 'ru':r'^(?:Здравствуйте|Добрый|Привет)'}
HREF = re.compile(r'(\bhref\s*=\s*)(["\'])(.*?)\2',re.I|re.S)
EXTRA_KAAX = ['/'+x+'/' for x in ('en','fr','it','de','pt','ru')] + ['/espacios-de-discrecion/'] + ['/espacios-de-discrecion/'+x+'/' for x in ('en','fr','it','de','pt','ru')]

class Doc(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True); self.text=text; self.lines=[0]
        self.lines += [m.end() for m in re.finditer(r'\n',text)]
        self.lang=None; self.canonical=None; self.h1=[]; self.title=[]; self.in_h1=False; self.in_title=False
        self.links=[]; self.forms=[]
        self.feed(text)
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=='html': self.lang=(a.get('lang') or '').lower().split('-')[0]
        if t=='link' and (a.get('rel') or '').lower()=='canonical': self.canonical=a.get('href')
        if t=='h1' and not self.h1: self.in_h1=True
        if t=='title' and not self.title: self.in_title=True
        if t=='br' and self.in_h1:self.h1.append(' ')
        if t=='form':self.forms.append(tuple(attrs))
        if t=='a' and a.get('href'):
            raw=self.get_starttag_text();line,col=self.getpos(); i=self.lines[line-1]+col
            self.links.append((i,i+len(raw),raw,a['href']))
    def handle_endtag(self,t):
        if t=='h1':self.in_h1=False
        if t=='title':self.in_title=False
    def handle_data(self,s):
        if self.in_h1:self.h1.append(s)
        if self.in_title:self.title.append(s)
    @property
    def topic(self):
        return ' '.join(''.join(self.h1 or self.title).split())

def is_wa(h):
    u=urlsplit(h)
    return u.scheme=='https' and u.netloc.lower()=='wa.me'

def intent(brand,lang,old):
    om=old.strip()
    if not om:return INFO[lang]
    if brand=='ccm':
        if om=='Hola, me gustaría pedir información sobre cocinas a medida.':return INFO[lang]
        if om.startswith('Cocina '):return ZONE_QUOTE[lang].format(place=om[7:])
        raise ValueError('Unknown CCM message: '+repr(om))
    if lang!='es':
        if om in ES_QUOTE:return QUOTE[lang]
        if om==ES_PHOTOS:return PHOTOS[lang]
        if om==ES_ZONE:return ZONE[lang]
    if lang=='ru' and om in RU_TRANSLIT:return RU_TRANSLIT[om]
    if not re.match(ALLOW_START[lang],om,re.I):raise ValueError('Unlocalized Kaax message: '+repr((lang,om)))
    return om

def rewrite(brand,original):
    host,name,numbers=BRANDS[brand]; doc=Doc(original)
    if doc.lang not in LABELS or not doc.canonical or not doc.topic or urlsplit(doc.canonical).netloc!=urlsplit(host).netloc:
        raise ValueError('Invalid metadata: '+repr((doc.lang,doc.canonical,doc.topic)))
    changes=[]
    for start,end,tag,href in doc.links:
        if not is_wa(href):continue
        u=urlsplit(href)
        if u.path.strip('/') not in numbers:raise ValueError('Unexpected phone: '+href)
        entries=parse_qsl(u.query,keep_blank_values=True)
        previous=[v for k,v in entries if k=='text']
        if len(previous)>1:raise ValueError('Multiple text params')
        old=previous[0] if previous else ''
        site_label,page_label,url_label=LABELS[doc.lang]
        context=f"\n{site_label}: {name}\n{page_label}: {doc.topic}\n{url_label}: {doc.canonical}"
        if old.endswith(context):continue
        if any('\n'+v[0]+': ' in old for v in LABELS.values()):raise ValueError('Existing different context, review')
        msg=intent(brand,doc.lang,old)+context
        query=[(k,v) for k,v in entries if k!='text']+[('text',msg)]
        new=urlunsplit((u.scheme,u.netloc,u.path,'&'.join(quote(k,safe='')+'='+quote(v,safe='') for k,v in query),u.fragment))
        m=HREF.search(tag)
        if not m or unescape(m.group(3))!=href:raise ValueError('Cannot isolate href')
        replacement=tag[:m.start(3)]+escape(new,quote=True)+tag[m.end(3):]
        changes.append((start,end,tag,replacement,href,new,msg))
    result=original
    for start,end,tag,replacement,*_ in reversed(changes): result=result[:start]+replacement+result[end:]
    after=Doc(result)
    assert doc.lang==after.lang and doc.canonical==after.canonical and doc.topic==after.topic and doc.forms==after.forms
    assert len(doc.links)==len(after.links)
    assert [h for *_,h in doc.links if not is_wa(h)]==[h for *_,h in after.links if not is_wa(h)]
    assert [urlsplit(h).path for *_,h in doc.links if is_wa(h)]==[urlsplit(h).path for *_,h in after.links if is_wa(h)]
    # Inverse patch using observed before/after tag positions proves every non-href byte identical.
    restore=result
    for oldlink,newlink in reversed(list(zip(doc.links,after.links))):
        if oldlink[3]==newlink[3]:continue
        s,e,tag,h=newlink;restore=restore[:s]+oldlink[2]+restore[e:]
    assert restore==original
    for *_,href,new,msg in changes:
        assert dict(parse_qsl(urlsplit(new).query))['text']==msg
        assert msg.endswith(context)
        assert urlsplit(href).path==urlsplit(new).path
    return result,doc,changes

def route_paths(brand,sitemap):
    host=BRANDS[brand][0]
    urls=list(dict.fromkeys(x.text.strip() for x in ET.parse(sitemap).getroot().iter() if x.tag.endswith('}loc')))
    if brand=='kaax':urls.extend(host+x for x in EXTRA_KAAX if host+x not in urls)
    return urls

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--brand',choices=BRANDS,required=True)
    ap.add_argument('--root',type=Path,required=True)
    ap.add_argument('--sitemap',type=Path,required=True)
    args=ap.parse_args()
    root=args.root.resolve(); sitemap=args.sitemap.resolve()
    if root not in sitemap.parents or not sitemap.is_file():
        raise ValueError('Sitemap outside target root')
    plans=[]; counts=Counter(); numbers=Counter(); langs=Counter()
    for url in route_paths(args.brand,sitemap):
        if urlsplit(url).netloc!=urlsplit(BRANDS[args.brand][0]).netloc:
            raise ValueError('Unexpected sitemap host: '+url)
        path=urlsplit(url).path.strip('/')
        rel=Path(unquote(path))
        if not rel.suffix:rel=rel/'index.html'
        target=(root/rel).resolve()
        if root not in target.parents or not target.is_file():
            raise ValueError('Missing/out-of-scope '+url)
        original=target.read_bytes().decode('utf-8')
        updated,doc,changes=rewrite(args.brand,original)
        if url.rstrip('/')!=doc.canonical.rstrip('/'):
            known={BRANDS['kaax'][0]+'/'+x+'/blog/' for x in ('en','fr','it','de','pt','ru')}
            assert args.brand=='kaax' and url in known and doc.canonical=='https://kaaxcreacion.com/blog/', (url,doc.canonical)
        again,_,repeat=rewrite(args.brand,updated)
        assert again==updated and not repeat
        counts['urls']+=1;counts['forms_unchanged']+=len(doc.forms)
        counts['existing_whatsapp_links']+=sum(is_wa(h) for *_,h in doc.links)
        if changes:
            counts['changed_pages']+=1;counts['links_changed']+=len(changes)
            langs[doc.lang]+=len(changes)
            for ch in changes:numbers[urlsplit(ch[4]).path.strip('/')]+=1
            plans.append((target,updated.encode('utf-8')))
    # Write only after all routes and byte-preservation checks pass.
    for target,content in plans:target.write_bytes(content)
    print(json.dumps({'brand':args.brand,'counts':dict(counts),'numbers_preserved':dict(numbers),'links_by_language':dict(langs),'all_other_bytes_unchanged':True,'idempotent':True},ensure_ascii=False))

if __name__=='__main__':main()
