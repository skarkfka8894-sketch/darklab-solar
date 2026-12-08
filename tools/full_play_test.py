import asyncio
from playwright.async_api import async_playwright
import os,sys
SH=os.environ.get('SH','/tmp/shots/')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1180,'height':820})
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    await pg.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.abort())
    await pg.add_init_script('window.__READSEC=0'); await pg.goto('http://localhost:8765/index.html?ban=2-1'); await pg.wait_for_timeout(800)
    await pg.click('#startBtn'); await pg.wait_for_timeout(300)
    for _ in range(3):
      await pg.click('#nx'); await pg.wait_for_timeout(200)
    await pg.click('#goBtn'); await pg.wait_for_timeout(1500)
    W=pg.wait_for_timeout
    async def ws():  # 학습지 팝업 닫기
      for _ in range(3):
        if await pg.is_visible('#ws.on'):
          await pg.wait_for_selector('#wsok:not([disabled])',timeout=8000); await pg.click('#wsok'); await W(400)
    async def spot(label):
      await pg.locator('.spot',has_text=label).first.click(); await W(1100)
    async def back(): await pg.click('#back'); await W(1100)
    async def cont():
      if await pg.is_visible('#x2'): await pg.click('#x2'); await W(700)
    async def choose(t): await pg.locator('.opt',has_text=t).first.click(); await W(400)
    await pg.click('#x'); await W(500)
    await pg.screenshot(path=SH+'31_hall_dots.png')
    await spot('복도 끝 문'); await spot('과학실 문'); await pg.click('#x'); await W(2200); await ws()
    # 교탁: 일부러 틀리기
    await spot('교탁'); await spot('출석부')
    await choose('위성'); await W(300); print('lock1',await pg.text_content('#cnt')); await W(900); await pg.screenshot(path=SH+'10_wrong1.png')
    await W(4200); await choose('혜성'); await W(300); print('lock2',await pg.text_content('#cnt')); await W(1200)
    await W(10500); await choose('위성'); await W(300); print('lock3',await pg.text_content('#cnt')); await W(10500); await choose('소행성'); await cont()
    await pg.click('.pick',force=True); await W(500)
    await back()
    await spot('사물함'); await spot('실험복'); await choose('위성'); await cont()
    await pg.click('.it[data-k=flashlight]'); await W(300); await pg.click('#hold'); await W(600)
    await spot('아래 칸'); await pg.click('#x'); await W(700)
    await pg.click('.pick',force=True); await W(800); await pg.click('#x'); await W(500)
    await back()
    await spot('칠판'); await W(2600)
    await spot('칠판'); await choose('혜성'); await cont(); await ws()
    await back()
    await spot('배전반'); await spot('배전반 문'); await spot('차단기'); await W(400)
    await pg.screenshot(path=SH+'14_match_start.png')
    for k in ['태양','행성','왜소 행성','소행성','혜성','위성']:
      await pg.click(f'.mcell.L[data-k="{k}"]'); await pg.click(f'.mcell.R[data-k="{k}"]'); await W(150)
    await W(800); await pg.click('#x'); await W(800); await ws()
    await back()
    await spot('실험대'); await spot('회로판'); await choose('태양'); await cont(); await W(400)
    await pg.screenshot(path=SH+'17_order.png')
    for t in ['수성','금성','지구','화성']:
      await pg.locator('.chip',has_text=t).first.click(); await W(200)
    await cont(); await W(500)
    path=await pg.evaluate('''()=>{const cs=[...document.querySelectorAll('.mz')];const cols=8;
      const W=cs.map(c=>{const g=getComputedStyle(c);return{n:parseInt(g.borderTopWidth),e:parseInt(g.borderRightWidth),s:parseInt(g.borderBottomWidth),w:parseInt(g.borderLeftWidth)}});
      const a=2*cols,b=2*cols+cols-1,prev={[a]:-1},q=[a];while(q.length){const c=q.shift();if(c===b)break;
      for(const [d,n] of [['n',c-cols],['e',c+1],['s',c+cols],['w',c-1]])if(!W[c][d]&&!(n in prev)){prev[n]=c;q.push(n)}}
      const p=[];for(let c=b;c!==-1;c=prev[c])p.unshift(c);
      return p.map(i=>{const r=cs[i].getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})}''')
    await pg.mouse.move(*path[0]); await pg.mouse.down()
    for x,y in path[1:]:
      await pg.mouse.move(x,y,steps=6)
    await pg.mouse.up(); await W(900)
    await pg.click('#x'); await W(500); await ws()
    await spot('오른쪽 서랍'); await pg.fill('#inp','2'); await pg.click('#chk'); await W(400); await cont(); await W(600); await pg.screenshot(path=SH+'20_drawer_ws.png'); await ws(); await W(1600)
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(400)
    await back(); await spot('아래 서랍')
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(400)
    await back(); await back()
    await pg.click('.it[data-k=key_dark]'); await W(300); await pg.click('#hold'); await W(500)
    await spot('뒷문'); await W(400); await pg.screenshot(path=SH+'21_gate_calc.png')
    await pg.fill('#inp','5'); await pg.click('#chk'); await W(400); await cont(); await W(600)
    await pg.click('#x'); await W(2400); await ws()
    await pg.mouse.move(700,420); await W(300)
    await spot('광학 선반')
    await spot('색 필터'); await pg.screenshot(path=SH+'50_qd1.png'); await choose('태양'); await choose('지구'); await choose('달'); await pg.click('#chk'); await W(500); await cont(); await ws()
    await spot('렌즈'); await choose('반사해서'); await cont()
    await spot('프리즘'); await pg.screenshot(path=SH+'51_phase.png')
    for t in ['삭','초승달','상현달','보름달','하현달','그믐달']:
      await pg.locator('.chip',has_text=t).first.click(); await W(200)
    await cont(); await back()
    await spot('벽 거울'); await pg.locator('.spot >> nth=0').click(position={'x':60,'y':60}); await W(1100); await choose('망 (보름달)'); await cont(); await back()
    await spot('실험대 위 상자'); await spot('자물쇠 걸린 상자'); await pg.fill('#inp','위상'); await pg.click('#chk'); await W(400); await cont(); await W(1600)
    for _ in range(3):
      await pg.click('.pick >> nth=0',force=True); await W(900)
      if await pg.is_visible('#veil.on'): await pg.click('#x'); await W(500)
    await back()
    await spot('광학 실험대'); await choose('오른쪽 반원'); await cont()
    await spot('어수선한 구석'); await W(300)
    for i in range(5):
      await pg.click(f'.hgt[data-i="{i}"]',force=True); await W(250)
    await W(900); await pg.click('#x'); await W(600)
    await spot('철문'); await spot('빛 감지기'); await W(300)
    for k in ['2,1','2,4','5,4']:
      await pg.locator(f'.mir[data-k="{k}"]').click(); await W(250)
    await W(1200); await pg.click('#x'); await W(500); await ws()
    await spot('손잡이'); await pg.fill('#inp','6'); await pg.click('#chk'); await W(400); await cont(); await W(600)
    await pg.click('#x'); await W(2400); await ws()
    await spot('왼쪽 스피커'); await pg.locator('.spot >> nth=0').click(position={'x':40,'y':40}); await W(900); await choose('온도가 낮아서'); await cont(); await back()
    await spot('믹서'); await spot('음량 손잡이'); await choose('흑점의 수가 많아진다'); await cont()
    await pg.evaluate("""()=>{window.__seq=[];
      new MutationObserver(ms=>{for(const m of ms){const t=m.target;if(t.classList&&t.classList.contains('pad')&&t.classList.contains('on')&&!(m.oldValue||'').split(' ').includes('on')&&document.querySelector('#sm').textContent.startsWith('잘'))window.__seq.push(+t.dataset.i)}})
      .observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true})}""")
    await spot('소리 버튼들')
    for r in range(4):
      await pg.wait_for_function("document.querySelector('#sm').textContent.startsWith('잘')",timeout=15000)
      await pg.wait_for_function("document.querySelector('#sm').textContent.startsWith('이제')",timeout=15000)
      seq=await pg.evaluate('window.__seq.splice(0)')
      for v in seq:
        await pg.click(f'.pad[data-i="{v}"]'); await W(320)
      await W(600)
    await W(1500); print('simon',await pg.evaluate('S.flags.simon')); await pg.click('#x'); await W(500); await ws(); await back()
    await spot('책상 서랍'); await spot('자물쇠 걸린 서랍'); await pg.fill('#inp','태양풍'); await pg.click('#chk'); await W(400); await cont(); await W(1700)
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(600)
    await back()
    await spot('카세트 플레이어'); await spot('카세트 플레이어'); await pg.click('#x'); await W(500)
    for k in ['battery','tape']:
      await pg.click(f'.it[data-k={k}]'); await W(300); await pg.click('#hold'); await W(400)
      await pg.locator('.spot >> nth=0').click(); await W(900)
    await pg.screenshot(path=SH+'62_tape.png'); await pg.click('#x'); await W(500)
    await choose('오로라'); await choose('무선 통신'); await choose('인공위성'); await pg.click('#chk'); await W(500); await cont(); await ws(); await back()
    await spot('창문'); await pg.locator('.spot >> nth=0').click(position={'x':30,'y':30}); await W(900)
    for t in ['광구','채층','코로나']:
      await pg.locator('.chip',has_text=t).first.click(); await W(200)
    await cont(); await back()
    await pg.click('.it[data-k=fork]'); await W(300); await pg.click('#hold'); await W(400)
    await spot('스탠드 마이크'); await W(900); await choose('쌀알 무늬'); await cont(); await ws()
    await spot('복도로 나가는 문'); await pg.fill('#inp','7'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await pg.screenshot(path=SH+'70_obs.png')
    await spot('계단 문'); await W(300); await pg.screenshot(path=SH+'71_gate_block.png'); await pg.click('#x'); await W(500)
    await spot('바닥의 별지도'); await choose('서쪽에서 동쪽으로'); await cont()
    await spot('밤하늘'); await choose('공전하기 때문에'); await cont(); await ws()
    await spot('관측 장비함'); await pg.screenshot(path=SH+'72_box.png'); await spot('자물쇠'); await pg.fill('#inp','연주'); await pg.click('#chk'); await W(400); await cont(); await W(1800)
    await pg.screenshot(path=SH+'73_box_open.png')
    await spot('별자리판'); await choose('북극성'); await cont()
    await spot('부품 사이 카드'); await W(3400)
    ks=await pg.evaluate("[...document.querySelectorAll('.mc')].map(e=>e.textContent.trim())")
    grp={}
    for j,k in enumerate(ks): grp.setdefault(k,[]).append(j)
    for k,(a,b) in grp.items():
      await pg.click(f'.mc[data-i="{a}"]'); await W(150); await pg.click(f'.mc[data-i="{b}"]'); await W(250)
    await W(1500); print('memory',await pg.evaluate('S.flags.memory')); await pg.click('#x'); await W(500); await ws(); await pg.click('.pick',force=True); await W(600); await back()
    await spot('망원경'); await pg.screenshot(path=SH+'74_scope.png'); await spot('관측 노트'); await choose('자전하기 때문에'); await cont()
    await spot('접안렌즈'); await pg.click('#x'); await W(400)
    await pg.click('.it[data-k=mirror]'); await W(300); await pg.click('#hold'); await W(400)
    await spot('경통 속'); await pg.click('#x'); await W(900); await pg.screenshot(path=SH+'76_stars.png')
    await pg.fill('#inp','일주'); await pg.click('#chk'); await W(400); await cont(); await ws(); await back()
    await spot('계단 문'); await pg.fill('#inp','8'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await pg.screenshot(path=SH+'80_club.png')
    await spot('행성 포스터'); await spot('태양계 포스터')
    for t in ['목성','토성','천왕성','해왕성']:
      await pg.locator('.chip',has_text=t).first.click(); await W(250)
    await W(400); await cont(); await ws()
    await spot('빈 쟁반'); await W(500); await pg.screenshot(path=SH+'83_sort.png')
    R={'수성':'지구','금성':'지구','지구':'지구','화성':'지구','목성':'목성','토성':'목성','천왕성':'목성','해왕성':'목성'}
    for _ in range(8):
      t=(await pg.text_content('#sc')).strip(); await pg.click(f'.sortbtns button[data-k="{R[t]}"]'); await W(200)
    await W(1200); print('sort',await pg.evaluate('S.flags.sort')); await pg.click('#x'); await W(500); await ws()
    await pg.screenshot(path=SH+'84_key.png'); await pg.click('.pick',force=True); await W(600); await back()
    await spot('칠판'); await pg.fill('#inp','화성'); await pg.click('#chk'); await W(400); await cont()
    await spot('책장 위'); await choose('금성'); await cont()
    await spot('책상'); await choose('지구'); await cont()
    await spot('천을 쓴 형체'); await pg.screenshot(path=SH+'85_cloth.png')
    await spot('천을 쓴 형체'); await choose('단단한 암석'); await cont()
    await spot('천을 쓴 형체'); await choose('고리가 있고'); await cont(); await W(2000); await pg.screenshot(path=SH+'86_scare.png'); await W(1600); await pg.click('#x'); await W(600); await back()
    await spot('동아리방 문'); await pg.fill('#inp','6'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await spot('표본장'); await spot('누런 액체 병'); await choose('일식'); await cont(); await W(500)
    await pg.click('.pick',force=True); await W(600); await back()
    await W(3200); await pg.click('#x'); await W(600)
    await spot('실험 책상'); await W(600)
    for k in ['개기일식','부분일식','개기월식','부분월식','삭','망']:
      await pg.click(f'.mcell.L[data-k="{k}"]'); await pg.click(f'.mcell.R[data-k="{k}"]'); await W(150)
    await W(1200); await pg.click('#x'); await W(600)
    await spot('서랍장'); await spot('자물쇠'); await choose('삭'); await cont(); await W(1700)
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(600)
    await back()
    await spot('인체 모형')
    async def put(k,area):
      await pg.click(f'.it[data-k={k}]'); await W(300); await pg.click('#hold'); await W(400)
      await spot(area); await W(700)
    async def order(ts):
      for t in ts:
        await pg.locator('.chip').filter(has_text=t).first.click(); await W(200)
      await W(400); await cont()
    await put('heart','텅 빈 가슴'); await order(['태양','지구','달']); await ws()
    await put('lung','텅 빈 가슴'); await choose('붉게 보인다'); await cont()
    await put('stomach','텅 빈 배'); await order(['태양','달','지구'])
    await put('liver','텅 빈 배'); await choose('망 (보름달)'); await cont(); await W(900)
    await pg.click('#x'); await W(500); await ws(); await back()
    await spot('복도로 나가는 문'); await pg.fill('#inp','8'); await pg.click('#chk'); await W(400); await cont(); await W(900)
    await pg.screenshot(path=SH+'96_final.png')
    print('slots',await pg.evaluate("[...document.querySelectorAll('#slots span')].map(e=>e.textContent).join('')"))
    print('solved',await pg.evaluate("MAIN_Q.filter(k=>!S.solved[k]).join(',')"))
    print('errors',errs)
asyncio.run(main())
