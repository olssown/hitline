"""Smoke test for party.html: one host and two phones over a mocked PeerJS.
Run:  python3 -m http.server 8000   (in the repo root)
      pip install playwright && playwright install chromium
      python3 tests/party_smoke_test.py
Expected: room code, lobby with Anna and Bo, a turn played, reconnect works, a multi-deck game in
"Players pick the pile" mode where a phone picks a pile and the card comes from that deck, and [] (no page
errors) at the end.
Options (environment): HITLINE_PORT (default 8000), HITLINE_SHOTS (screenshot folder, default /tmp).
"""
from playwright.sync_api import sync_playwright
import urllib.parse as U, json, os
BASE='http://127.0.0.1:%s/'%os.environ.get('HITLINE_PORT','8000')
SHOTS=os.environ.get('HITLINE_SHOTS','/tmp')
shot=lambda n:os.path.join(SHOTS,n)
W="data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQAAAAA="
def it(r):
    q=U.parse_qs(U.urlparse(r.request.url).query); cb=q.get('callback',[None])[0]; term=q['term'][0]
    body=json.dumps({"results":[{"artistName":term,"trackName":term,"previewUrl":W}]})
    r.fulfill(body=(cb+'('+body+')') if cb else body,content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
mock=open('tests/mock-peer.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context();ctx.add_init_script(mock);ctx.route('https://itunes.apple.com/**',it);ctx.route('https://unpkg.com/**',lambda r:r.fulfill(body='',content_type='text/javascript'))
    errs=[]
    host=ctx.new_page();host.set_viewport_size({'width':1280,'height':900});host.on('pageerror',lambda e:errs.append('H '+str(e)))
    host.goto(BASE+'party.html#party');host.wait_for_timeout(400)
    host.click('#pOpen');host.wait_for_timeout(300);code=host.inner_text('#pCode');print('code',code)
    phones=[]
    for n in ['Anna','Bo']:
        ph=ctx.new_page();ph.set_viewport_size({'width':390,'height':844});ph.on('pageerror',lambda e:errs.append('P '+str(e)))
        ph.goto(BASE+f'party.html?join={code}');ph.evaluate(f"localStorage.setItem('party_pid',JSON.stringify('pid_{n}'))");ph.reload();ph.wait_for_timeout(200);ph.fill('#qName',n);ph.click('#qGo');ph.wait_for_timeout(400)
        phones.append(ph)
    print('lobby:',host.inner_text('#pPlayers').replace('\n',' '));print('phone1:',phones[0].inner_text('#qBanner'))
    host.screenshot(path=shot('h1.png'))
    host.click('#pStart');host.wait_for_timeout(400)
    a=phones[0] if 'Your turn' in phones[0].inner_text('#qBanner') else phones[1];print('A banner:',a.inner_text('#qBanner').replace('\n',' '))
    print('B banner:',phones[1].inner_text('#qBanner').replace('\n',' '))
    a.click('#qDraw');a.wait_for_timeout(500);print('host msg:',host.inner_text('#pMsg'));
    cur=host.evaluate("()=>null")
    a.screenshot(path=shot('a1.png'))
    a.fill('#qArtist','x');a.click('[data-qslot="0"]');a.wait_for_timeout(500)
    print('A after place:',a.inner_text('#qBanner').replace('\n',' '))
    host.screenshot(path=shot('h2.png'))
    a.wait_for_timeout(1900)
    for bid in ['#qKeep','#qNext','#qStop']:
        if a.is_visible(bid): print('click',bid);a.click(bid if bid!='#qKeep' else '#qStop');break
    a.wait_for_timeout(500)
    print('B banner:',phones[1].inner_text('#qBanner').replace('\n',' '))
    # reconnect test
    phones[1].reload();phones[1].wait_for_timeout(200);phones[1].click('#qGo');phones[1].wait_for_timeout(500)
    print('B after reload:',phones[1].inner_text('#qBanner').replace('\n',' '),'| players',host.evaluate("()=>document.querySelectorAll('#pScore .pl').length"))
    phones[1].screenshot(path=shot('b1.png'))
    # multi-deck + pick mode: back to the lobby, choose two decks and "Players pick the pile"
    host.click('#pEnd');host.click('#pEnd');host.wait_for_timeout(300)
    host.click('#lDecks [data-deck="80s"]');host.click('#lDecks [data-deck="90s"]');host.click('#lDecks [data-order="pick"]')
    print('lobby decks:',host.inner_text('#lDecks .dsum'))
    host.click('#pStart');host.wait_for_timeout(500)
    names=host.eval_on_selector_all('#pPiles .pile b','els=>els.map(e=>e.textContent)')
    print('host piles:',names)
    a=next(ph for ph in phones if 'Your turn' in ph.inner_text('#qBanner'))
    print('A sees piles:',a.eval_on_selector_all('#qPiles .pile:not(:disabled) b','els=>els.map(e=>e.textContent)'),'| draw button hidden:',a.is_hidden('#qDraw'))
    left=lambda:host.eval_on_selector_all('#pPiles .pile small','els=>els.map(e=>e.textContent)')
    before=left();a.screenshot(path=shot('a2_piles.png'))
    a.click('#qPiles [data-pile="2"]');host.wait_for_timeout(330);host.screenshot(path=shot('h3_flight.png'))
    host.wait_for_timeout(900);after=left();print('piles before/after:',before,after)
    print('host msg:',host.inner_text('#pMsg'))
    a.click('[data-qslot="0"]');host.wait_for_timeout(500)
    lab=host.eval_on_selector('#pBigFront .dkl','e=>e.textContent');print('revealed card deck:',lab,'| from the picked pile:',lab==names[2])
    host.screenshot(path=shot('h4_reveal.png'))
    # host reload mid-game keeps the piles
    host.wait_for_timeout(1800);before=left();host.reload();host.wait_for_timeout(900)
    print('after host reload piles:',left(),'same:',left()==before)
    print(errs)
