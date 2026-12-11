"""Background video: real playback, loop, pause, motion preferences and fallback."""
from pathlib import Path
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1] if len(sys.argv) > 1 else 'https://127.0.0.1:8182/'
root = Path(__file__).resolve().parents[1]
for name, limit in [('hero-drone-hq.mp4', 12000000), ('hero-drone-mobile-hq.mp4', 6000000), ('hero-drone-poster-hq.webp', 250000)]:
    assert (root/'dist/assets'/name).stat().st_size < limit, name
local = urlsplit(base).hostname in ['127.0.0.1', 'localhost']
with sync_playwright() as p:
    for name, launcher, options in [('Edge',p.chromium,{'channel':'msedge'}),('Firefox',p.firefox,{}),('WebKit',p.webkit,{})]:
        if len(sys.argv)>2 and name != sys.argv[2]: continue
        browser = launcher.launch(headless=True, **options)
        for width in [390, 1440]:
            context = browser.new_context(viewport={'width':width,'height':900}, ignore_https_errors=local)
            page = context.new_page(); errors=[]
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(base, wait_until='networkidle')
            page.wait_for_function('() => heroVideo.currentTime > .2 || heroVideo.error', timeout=15000, polling=100)
            if page.evaluate('Boolean(heroVideo.error)'):
                assert name == 'WebKit' and page.evaluate('heroVideo.error.code') == 4
                expect(page.locator('#hero-video-toggle')).to_be_hidden()
                expect(page.locator('h1')).to_be_visible()
                print('PASS WebKit Windows codec unavailable: static poster fallback',width)
                context.close()
                continue
            assert page.evaluate("heroVideo.muted && heroVideo.loop && heroVideo.hasAttribute('playsinline')")
            assert ('mobile' in page.evaluate('heroVideo.currentSrc')) == (width <= 800)
            if name != 'WebKit':
                # Windows WebKit seeking/long-running playback can stall its automation process.
                # Verify actual loop transitions in Edge/Firefox; WebKit verifies playback and controls.
                page.evaluate('heroVideo.currentTime = heroVideo.duration - .2')
                page.wait_for_function('() => heroVideo.currentTime < 2 && !heroVideo.paused', polling=100)
            page.locator('#hero-video-toggle').click()
            page.wait_for_function('() => heroVideo.paused', polling=100)
            before=page.evaluate('heroVideo.currentTime');page.wait_for_timeout(250)
            assert abs(page.evaluate('heroVideo.currentTime')-before)<.1
            page.locator('#hero-video-toggle').click()
            page.wait_for_function('() => !heroVideo.paused', polling=100)
            page.locator('footer').scroll_into_view_if_needed()
            page.wait_for_function('() => heroVideo.paused', polling=100)
            page.evaluate('scrollTo(0,0)')
            page.wait_for_function('() => !heroVideo.paused', polling=100)
            page.emulate_media(reduced_motion='reduce')
            page.wait_for_function('() => heroVideo.paused', polling=100)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert not errors, errors
            context.close()
        for mode in ['reduced','saveData','error','no-js']:
            context=browser.new_context(viewport={'width':390,'height':844},ignore_https_errors=local, reduced_motion='reduce' if mode=='reduced' else 'no-preference',java_script_enabled=mode!='no-js')
            page=context.new_page(); media=[]
            page.on('request',lambda r:media.append(r.url) if '.mp4' in r.url else None)
            if mode=='saveData':page.add_init_script("Object.defineProperty(navigator,'connection',{value:{saveData:true}})")
            if mode=='error':page.route('**/*.mp4',lambda route:route.abort())
            page.goto(base,wait_until='networkidle')
            if mode=='error' and name=='WebKit':
                # WebKit's native media network can bypass Playwright routing.
                page.evaluate("heroVideo.src='assets/qa-intentionally-missing-video.mp4';heroVideo.load()")
            expect(page.locator('h1')).to_be_visible()
            if mode in ['reduced','saveData','no-js']:assert not media,(mode,media)
            if mode in ['reduced','saveData']:
                assert page.evaluate('heroVideo.paused')
                page.locator('#hero-video-toggle').click()
                page.wait_for_function('() => heroVideo.currentTime > .1 || heroVideo.error', polling=100)
                assert page.evaluate('!heroVideo.paused || heroVideoUnavailable')
            if mode=='error':
                expect(page.locator('.hero')).to_have_class(__import__('re').compile('hero-video-unavailable'))
                expect(page.locator('#hero-video-toggle')).to_be_hidden()
            context.close()
        browser.close()
        print('PASS',name,'video checks and graceful fallback where codec unavailable')
