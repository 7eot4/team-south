"""SEO release gate: metadata, crawlability, sitemap and truthful business data."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
settings=json.loads((ROOT/'seo.json').read_text(encoding='utf-8'))
url=settings['url']

class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.tags=[];self.text=[];self.json_data=[];self.in_data=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append((tag,a))
        if tag=='script':self.in_data=a.get('type')=='application/ld+json'
    def handle_endtag(self,tag):
        if tag=='script':self.in_data=False
    def handle_data(self,data):
        (self.json_data if self.in_data else self.text).append(data)

page=Page();page.feed((DIST/'index.html').read_text(encoding='utf-8'))
assert next(a['lang'] for t,a in page.tags if t=='html')=='pl'
assert sum(t=='h1' for t,a in page.tags)==1
metas={a.get('name',a.get('property')):a.get('content') for t,a in page.tags if t=='meta'}
robots=metas['robots'].lower().split(',')
assert 'index' in robots and 'follow' in robots and not {'noindex','nofollow','none'}&set(robots)
assert metas['description']==settings['description']
assert 30<=len(settings['title'])<=65 and 100<=len(metas['description'])<=170
assert settings['title'] in ''.join(page.text)
assert [a['href'] for t,a in page.tags if t=='link' and a.get('rel')=='canonical']==[url]
assert urlsplit(url).scheme=='https' and not urlsplit(url).query and not urlsplit(url).fragment
assert metas['og:url']==url and metas['og:title']==settings['title']
assert metas['og:description']==metas['twitter:description']==metas['description']
assert metas['og:image']==metas['twitter:image']==url+'assets/share.jpg'
assert (DIST/'assets/share.jpg').is_file()
assert metas['og:image:width']=='1200' and metas['og:image:height']=='630'
assert metas['twitter:card']=='summary_large_image'
sitemap=ET.parse(DIST/'sitemap.xml').getroot()
assert [e.text for e in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]==[url]
assert len(page.json_data)==1
data=json.loads(page.json_data[0]);assert data['@context']=='https://schema.org'
graph={item['@id']:item for item in data['@graph']}
firm=graph[url+'#firma'];site=graph[url+'#website'];webpage=graph[url+'#webpage']
assert firm['@type']=='GeneralContractor' and firm['name']=='TEAM SOUTH'
assert all(item['url']==url for item in graph.values())
assert firm['address']==settings['business']['address']
assert firm['telephone']==settings['business']['telephone'] and firm['email']==settings['business']['email']
assert any(t=='a' and a.get('href')=='tel:'+firm['telephone'] for t,a in page.tags)
assert any(t=='a' and a.get('href')=='mailto:'+firm['email'] for t,a in page.tags)
visible=' '.join(page.text)
assert firm['address']['streetAddress'] in visible and firm['address']['postalCode'] in visible
assert site['publisher']['@id']==webpage['about']['@id']==firm['@id']
assert webpage['isPartOf']['@id']==site['@id']
assert 'aggregateRating' not in firm and 'openingHoursSpecification' not in firm and 'priceRange' not in firm
assert len(firm['hasOfferCatalog']['itemListElement'])==5
print('PASS SEO: indexable HTML, language/headings, metadata/canonical, social preview, sitemap, business facts and graph references.')
