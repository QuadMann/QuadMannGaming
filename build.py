from pathlib import Path
import json, html, re

ROOT=Path(__file__).parent
D=ROOT/'dist'
def esc(s): return html.escape(str(s),quote=True)
socials=[('YouTube','https://www.youtube.com/@QuadMannGaming'),('Instagram','https://www.instagram.com/quadmanngaming/'),('TikTok','https://www.tiktok.com/@quadmanngaming'),('Twitch','https://www.twitch.tv/quadmanngaming')]
pages=[('Home','/'),('My Story','/my-story/'),('How the QuadStick Works','/how-it-works/'),('My QS Spreadsheets','/qs-spreadsheets/'),('My Best Clips','/clips/'),('My Style','/my-style/'),('Where to Buy a QuadStick','/quadstick/'),('FAQ','/faq/'),('Contact Me','/contact/')]
def pic(name,alt,cls='',eager=False):
 return f'<img src="/assets/{name}.webp" alt="{esc(alt)}" class="{cls}" loading="{"eager" if eager else "lazy"}" decoding="async">'
def button(text,url,secondary=False): return f'<a class="button {"secondary" if secondary else ""}" href="{url}">{text} <span aria-hidden="true">↗</span></a>'
def intro(kicker,title,desc): return f'<header class="page-intro"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{desc}</p></header>'
videos=[
 {'id':'cYu3jW1fjEo','title':'Quadriplegic Chase Down','game':'Fortnite','views':'51K','duration':'Short','short':True,'popular':True},
 {'id':'b8s3MyxZDIM','title':'NO HANDS V NO AWARENESS Battlefield 6!','game':'Other Games','views':'35K','duration':'Short','short':True,'popular':True},
 {'id':'EPQALTyaQFM','title':'I’m Lovin It!','game':'Fortnite','views':'25K','duration':'Short','short':True,'popular':True},
 {'id':'8-1le6ftyG4','title':'Don’t Get Mad, Get Skewered!','game':'Halo','views':'13K','duration':'Short','short':True,'popular':True},
 {'id':'MaUrdWCgAzM','title':'NO HANDS BO6 Zipline Sacrifice','game':'Call of Duty','views':'17K','duration':'Short','short':True,'popular':True},
 {'id':'ws9bZqnLKhU','title':'Call of Duty: BO6 1st Place Free for All (Sniper Only)','game':'Call of Duty','views':'1.2K','duration':'10:18','popular':True},
 {'id':'iTsTO73FNwo','title':'Call of Duty: BO6 2nd Place Free for All','game':'Call of Duty','views':'731','duration':'10:45','popular':True},
 {'id':'QMOfRHxhFNc','title':'Call of Duty BO6 1st Place Hardcore FFA By Mouth!','game':'Call of Duty','views':'528','duration':'7:12','popular':True},
 {'id':'i_RyC0_uEvQ','title':'Halo 2 Final Mission: The Great Journey (QuadStick)','game':'Halo','views':'136','duration':'10:21'},
 {'id':'_ttjHO2wzpM','title':'Halo CE Final Mission (No Hands)','game':'Halo','views':'133','duration':'10:24'},
 {'id':'S0xG0JWd3W4','title':'NO HANDS Full Battle With The Ninth Sister','game':'Story-Driven Adventures','views':'342','duration':'8:56'},
 {'id':'RVJRxIxq0LI','title':"Using Only My Mouth To Beat Hogwarts Legacy's Charles Rockwoods Trial",'game':'Story-Driven Adventures','views':'187','duration':'7:23'},
 {'id':'LcR01JUlcJ8','title':'FIFA 23 Victory on "World Class" Difficulty','game':'Other Games','views':'275','duration':'16:00'},
 {'id':'DyaEnPKw554','title':'NO HANDS Battlefield X Redbull Motocross','game':'Other Games','views':'180','duration':'8:14'}
]
tutorials=[
 {'id':'qOExVkAdOSw','title':'How I Game Using the QuadStick!!','game':'The full setup','duration':'4:20'},
 {'id':'3QqqepMc0z0','title':'How I Play Halo Using The QuadStick!','game':'Halo','duration':'3:11'},
 {'id':'F4wXCA9QV_4','title':'How I play Hogwarts Legacy On QuadStick!','game':'Hogwarts Legacy','duration':'3:40'},
 {'id':'vzcjNs66qOY','title':'How I Play GTA V With No Hands','game':'GTA V','duration':'2:35'}
]
def card(v):
 if v['id']=='cYu3jW1fjEo':
  return f'''<article class="video-card" data-game="Fortnite" data-popular="true"><a class="video-thumb" href="https://www.youtube.com/shorts/{v['id']}" aria-label="Watch {esc(v['title'])} on YouTube"><img src="https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true">↗</span><span class="duration">Short · YouTube</span></a><div class="video-info"><p class="eyebrow">Fortnite</p><h3>{esc(v['title'])}</h3><div class="video-meta"><span>51K views</span><a href="https://www.youtube.com/shorts/{v['id']}">Watch on YouTube ↗</a></div></div></article>'''
 return f'''<article class="video-card" data-game="{esc(v['game'])}" data-popular="{str(v.get('popular',False)).lower()}"><button class="video-thumb" data-video="{v['id']}" data-short="{str(v.get('short',False)).lower()}" data-title="{esc(v['title'])}" aria-label="Watch {esc(v['title'])}"><img src="https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg" alt="" loading="lazy"><span class="play" aria-hidden="true">▶</span><span class="duration">{v.get('duration','')}</span></button><div class="video-info"><p class="eyebrow">{esc(v['game'])}</p><h3>{esc(v['title'])}</h3><div class="video-meta"><span>{v.get('views','')+' views' if 'views' in v else 'Setup walkthrough'}</span><a href="https://www.youtube.com/watch?v={v['id']}">Watch on YouTube ↗</a></div></div></article>'''
def cta(): return '<section class="closing"><div><p class="eyebrow">GOOD GAMES. GOOD COMPANY.</p><h2>Let’s connect.</h2></div>'+button('Find me online','/contact/')+'</section>'
home=f'''<section class="hero"><div class="hero-copy"><p class="eyebrow"><span class="dot"></span> QUADMANN GAMING</p><h1>Same passion.<br>A different<br><em>way to play.</em></h1><p>Gaming brought competition back into my life. With a mouth-operated QuadStick, I play with friends, chase wins, and get lost in great stories.</p><div class="actions">{button('Watch My Best Clips','/clips/')}{button('Meet QuadMann','/my-story/',True)}</div></div><div class="hero-art"><span class="orbit" aria-hidden="true"></span><span class="hero-word" aria-hidden="true"><span>PLAY WITH</span><strong>STYLE!</strong></span>{pic('portrait','QuadMann smiling with his mouth-operated gaming controller','hero-person',True)}<div class="image-note"><span class="dot"></span> MY SETUP. MY GAME.</div></div></section>
<div class="game-strip" aria-label="Games I play"><span>IN THE ROTATION</span><b>CALL OF DUTY</b><b>HALO</b><b>FORTNITE</b><b>STAR WARS JEDI</b><b>HOGWARTS LEGACY</b></div>
<section class="section"><div class="section-heading"><div><p class="eyebrow">PRESS PLAY</p><h2>A little friendly competition.</h2></div><a class="text-link" href="/clips/">Explore my clips <span aria-hidden="true">↗</span></a></div><div class="video-grid">{card(videos[0])}{card(videos[4])}{card(videos[3])}</div></section>
<section class="split feature"><div class="device-image">{pic('quadstick','Front view of a QuadStick with its mouthpiece and tubing')}<span class="photo-label">THE CONTROLLER BEHIND THE GAMEPLAY</span></div><div><p class="eyebrow">HOW I PLAY</p><h2>A few sips.<br>A few puffs.<br><em>A whole lot of possibility.</em></h2><p>I use my mouth to move the joystick, sip and puff to activate commands, and my bottom lip to use the lip control. Every game gets a setup that works for me.</p>{button('See how the QuadStick works','/how-it-works/',True)}</div></section>
<section class="split story-teaser"><div><p class="eyebrow">BEYOND THE CONTROLLER</p><h2>Still me.<br>Still competitive.</h2><p>From cross country in Raleigh to finding my way back to competition through gaming, this is the story behind QuadMann.</p>{button('Read My Story','/my-story/',True)}</div><figure>{pic('arches','QuadMann visiting a natural sandstone arch in Utah')}<figcaption>A little adventure beyond the screen.</figcaption></figure></section>{cta()}'''

story_sections=[
 ('Growing Up in Raleigh',"I grew up in Raleigh, North Carolina, and sports were a big part of my life. Over the years, I played soccer and lacrosse, plus one season of football—which was enough for me to know it wasn’t my sport.\nIn high school, I focused mainly on cross country and track. During my senior year, my 5K times were around 17 minutes, and my personal best in the mile was about 4 minutes and 47 seconds. Our cross country team finished second at the state championship. We had hoped to win, so that finish was disappointing at the time, even though we had accomplished a lot together.\nI also competed in pole vault during my junior and senior years. Outside of sports, I earned my Eagle Scout rank during my senior year of high school.\nBeing active, working toward a goal, and competing alongside others were all big parts of who I was growing up.",'cross-country','Runners competing in a cross country race','Cross country days.'),
 ('The Summer Everything Changed',"When I was 18, during the summer between high school graduation and my freshman year of college, I sustained a spinal cord injury in a diving accident. I was on a mission trip on the island of Eleuthera in the Bahamas.\nI was flown to Jackson Memorial Hospital in Miami, where I underwent an 11-hour surgery for a C4–C5 spinal cord injury. After spending roughly one to two months in the ICU, I transferred to the Shepherd Center in Atlanta, Georgia. There, I continued rehabilitation until I was off the ventilator and strong enough to return home.",'bahamas-group','A group standing together by the ocean on the Bahamas trip','With the group in the Bahamas.'),
 ('Continuing My Education',"Once I was home, I continued my education through online and in-person classes at NC State, Wake Tech, and UNC. Eventually, I earned enough credits to transfer to the University of North Carolina full time, where I graduated with a degree in Management and Society and a minor in Philosophy.\nToday, I work in digital content, social media, and marketing for a healthcare practice. I’m also a licensed real estate agent with Cox Distinctive Properties LLC.",'graduation','QuadMann outside a UNC building decorated for graduation','Graduation at UNC.'),
 ('Finding Competition Again',"After my injury, one of the things I missed most was competing. As a quadriplegic who uses a sip-and-puff wheelchair, I struggled to find an activity where I could compete alongside my friends.\nThen I started using the QuadStick.\nIt has changed my life in a meaningful way. Gaming has given me a way to reconnect with the competitive side of myself and spend time doing something I love with my friends. I play games like Halo, Call of Duty, FIFA, and Fortnite, and I love the teamwork, the competition, and the moments we share.\nI’ve also discovered how much I enjoy story-driven games, including the Star Wars Jedi series and Hogwarts Legacy.\nQuadMann Gaming is where I share that part of my life: the games, the setup, the big plays, and the fun of getting to compete again.",'gaming-scene','QuadMann smiling with his controller against a colorful gaming backdrop','Back in the game.')
]
story=intro('MY STORY','The person behind<br><em>the player.</em>','Raleigh roots. A love of competition. And a new way to get back in the game.')
for i,(title,copy,img,alt,caption) in enumerate(story_sections):
 story+=f'<section class="story-section"><div class="chapter">0{i+1}</div><div class="story-copy"><h2>{title}</h2>'+''.join(f'<p>{p}</p>' for p in copy.split('\n'))+f'</div><figure>{pic(img,alt)}<figcaption>{caption}</figcaption></figure></section>'
gallery=[('childhood','A childhood photo of two children sledding','Childhood memories'),('skiing','A skier airborne on a snowy slope','Skiing'),('bahamas','Two people together during the Bahamas trip','The Bahamas trip'),('arches','QuadMann beneath a sandstone arch in Utah','Exploring Utah'),('skydiving','QuadMann tandem skydiving with an instructor','Skydiving')]
story+='<section class="section"><div class="section-heading"><div><p class="eyebrow">LIFE OUTSIDE THE GAME</p><h2>A few more memories.</h2></div><span class="muted">Select a photo to take a closer look.</span></div><div class="photo-grid">'+''.join(f'<button class="photo-button" data-gallery="{i}" aria-label="View photo: {esc(c)}">{pic(n,a)}<span>{c} <span aria-hidden="true">↗</span></span></button>' for i,(n,a,c) in enumerate(gallery))+'</div></section>'+cta()

how=intro('HOW THE QUADSTICK WORKS','My mouth.<br><em>My controller.</em>','A closer look at the setup that lets me jump into a match, explore a new world, and play alongside my friends.')
how+=f'''<section class="split setup-overview"><div class="device-image">{pic('quadstick','QuadStick controller showing the mouthpiece, joystick assembly, and tubing')}<span class="photo-label">A CLOSER LOOK AT THE CONTROLLER</span></div><div><p class="eyebrow">THE BASICS</p><h2>Here’s how I play.</h2><p>My QuadStick lets me play using my mouth. In my setup, I sip or puff through three main openings in the mouthpiece to activate different commands. Different combinations let me perform different actions.</p><p>I also move the joystick with my mouth and use a lip control beneath the mouthpiece that I activate with my bottom lip. I can customize the controls for different games.</p><a class="text-link" href="https://www.quadstick.com/">Explore official QuadStick information ↗</a></div></section><section class="controls-grid" aria-label="My controller inputs"><article><span class="control-number">01</span><h2>Sip &amp; puff</h2><p>Breathing in or out through the mouthpiece activates commands. Different combinations give me more options.</p></article><article><span class="control-number">02</span><h2>Move the joystick</h2><p>I move the joystick with my mouth. What that movement does depends on the controls I’ve set for the game.</p></article><article><span class="control-number">03</span><h2>Use my bottom lip</h2><p>The lip control gives me another input, right beneath the mouthpiece.</p></article></section><section class="section"><div class="section-heading"><div><p class="eyebrow">SEE IT IN ACTION</p><h2>From setup to gameplay.</h2></div></div><div class="video-grid two">{''.join(card(v) for v in tutorials)}</div><div class="coming-soon"><span class="eyebrow">CALL OF DUTY</span><h3>A dedicated controls walkthrough is coming soon.</h3><p>In the meantime, see the setup in action in my Call of Duty clips.</p><a class="text-link" href="/clips/?game=Call%20of%20Duty">Watch Call of Duty gameplay ↗</a></div><p class="small muted">These explanations describe my setup. Models, accessories, and compatibility vary; check the official QuadStick website for current product details.</p></section>{cta()}'''

clips=intro('MY BEST CLIPS','Good games.<br><em>Great moments.</em>','Sniper wins, boss battles, and a little friendly competition. Pick a game and press play.')
clips+='<section class="clip-library"><div class="filter-bar" role="group" aria-label="Filter clips by game">'+''.join(f'<button class="filter {"active" if g=="All Games" else ""}" aria-pressed="{str(g=="All Games").lower()}" data-filter="{esc(g)}">{g}</button>' for g in ['All Games','Call of Duty','Halo','Fortnite','Story-Driven Adventures','Other Games'])+'</div><div class="library-heading"><p id="clip-count" class="muted" aria-live="polite">14 videos to explore</p><label class="sort-label">Show <select id="clip-sort"><option value="all">All selections</option><option value="popular">Popular gameplay picks</option></select></label></div><div class="video-grid" id="clip-grid">'+''.join(card(v) for v in videos)+'</div><p id="clip-empty" class="coming-soon" hidden>No popular picks in this category yet. Choose “All selections” to see its videos.</p><p class="small muted">A curated selection from my channel. Popular gameplay picks follow YouTube’s Popular videos and Shorts listings. Displayed view counts were checked October 18, 2026 and do not update automatically.</p></section><section class="channel-banner">'+pic('gaming-banner','QuadMann Gaming artwork featuring video game characters')+'<div><p class="eyebrow">THERE’S MORE ON YOUTUBE</p><h2>Keep the playlist going.</h2><p>Find more gameplay, Shorts, and conversations on my channel.</p>'+button('Visit my YouTube channel',socials[0][1])+'</div></section>'+cta()


# QuadStick profile directory — source of truth for the downloadable configuration links
qs_profiles = json.loads("[{\"group\":\"Xbox & game profiles\",\"name\":\"Basic Xbox FPS Profile\",\"url\":\"https://docs.google.com/spreadsheets/d/1GP-Czag-ZSRbKkxDIMc7n1jhavuW6KHWpZWhNzmwx_g/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"GTA 6\",\"url\":\"https://docs.google.com/spreadsheets/d/1oHf53hHEWTyNKFo78mPw-O_3eObIBCAkCiSvH_atRUM/edit?gid=239917293#gid=239917293\"},{\"group\":\"Xbox & game profiles\",\"name\":\"GTA 5\",\"url\":\"https://docs.google.com/spreadsheets/d/1cuEFn41llPfHNp-Z2e40bY-RPY1IG39oDDKS51byILQ/edit?gid=358703856#gid=358703856\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Call of Duty\",\"url\":\"https://docs.google.com/spreadsheets/d/1P3-f8Bdd0BqYNz8O2MtYPToab-nYQS9AO4cki9Id1iY/edit?gid=229002792#gid=229002792\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Fortnite\",\"url\":\"https://docs.google.com/spreadsheets/d/1nkXOs7FPlNCXdOxNmNo_grQW5GfRGTTdX0sULwPh1Rs/edit?gid=229002792#gid=229002792\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Battlefield 6\",\"url\":\"https://docs.google.com/spreadsheets/d/1l2CPQ8oGmjbYkXoCO-jExG005WlA94A9fU_QvamgAPk/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Arc Raiders\",\"url\":\"https://docs.google.com/spreadsheets/d/1p9tp1KzFxWtXSEBQtp4cszuIUpK34NcFM_f59kX7ijs/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Halo\",\"url\":\"https://docs.google.com/spreadsheets/d/1aTlelHORdS9hjvfYIw-lCTyxj_ZwNCt4e_71mL7zeDE/edit?gid=229002792#gid=229002792\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Star Wars Jedi Fallen Order\",\"url\":\"https://docs.google.com/spreadsheets/d/1tdwLIJCX2Z9HP710RGviq68oJPEbAarnxVaD87p6bYw/edit?gid=12#gid=12\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Star Wars Jedi Survivor\",\"url\":\"https://docs.google.com/spreadsheets/d/1IYtesi1nzGugwbdTW9UPvynyna8NXKM5Hzg1t9UgcBg/edit?gid=12#gid=12\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Star Wars Battlefront 2\",\"url\":\"https://docs.google.com/spreadsheets/d/1XvSmm_Wl43f99vkJnFA1jnTGQ_qj7RyUlSvxqNGoVtY/edit?gid=12#gid=12\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Star Wars Squadrons\",\"url\":\"https://docs.google.com/spreadsheets/d/1u3Buc4DrLDpAcJH_OZCdTWdIjhw6arqM__-2LGvvA6c/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Star Wars Galactic Racer\",\"url\":\"https://docs.google.com/spreadsheets/d/1mm0znv9_1UMolhyIratpOO2_GeF4jDLbuCaWjGTybzE/edit?gid=358703856#gid=358703856\"},{\"group\":\"Xbox & game profiles\",\"name\":\"FIFA\",\"url\":\"https://docs.google.com/spreadsheets/d/1RPwxp1ryxrvm4MOKNPLzX9zt0obcoLZ4RxRyVaUgXHw/edit?gid=358703856#gid=358703856\"},{\"group\":\"Xbox & game profiles\",\"name\":\"007 First Light\",\"url\":\"https://docs.google.com/spreadsheets/d/1gXboTbbpNiAZxIac7YGE-X1Wyfb4zDg-8Nvu5xLf3OA/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Overwatch\",\"url\":\"https://docs.google.com/spreadsheets/d/1auzeWlfOnsOdxGBsyaNML1YOGQIJFXjDZDf2wRBllbs/edit?usp=sharing\"},{\"group\":\"Xbox & game profiles\",\"name\":\"Forza 5\",\"url\":\"https://docs.google.com/spreadsheets/d/15lCYF0UxYR1UupX1bGKs589cbRwlNYbhSpQhWq0sdQ4/edit?usp=sharing\"},{\"group\":\"PC\",\"name\":\"Basic PC FPS Profile\",\"url\":\"https://docs.google.com/spreadsheets/d/1S5K_UgIjmmB1hU-PWc1HlH0vtjIUH5ol-HyJ2A1w2_k/edit?usp=sharing\"},{\"group\":\"Nintendo Switch\",\"name\":\"Nintendo Switch Profiles\",\"url\":\"https://docs.google.com/spreadsheets/d/1KSAFfgpLHCo4CQw7b2ZlWry5ph0ziHkLy9Yn0tBzuzc/edit?usp=sharing\"},{\"group\":\"Nintendo Switch\",\"name\":\"Hogwarts Legacy\",\"url\":\"https://docs.google.com/spreadsheets/d/1Ym8tcL6B9-Ib9L_puraJXE2vpeMlu4wcnyzJN3DikpE/edit?gid=229002792#gid=229002792\"},{\"group\":\"Nintendo Switch 2\",\"name\":\"Nintendo Switch 2 Profiles\",\"url\":\"https://docs.google.com/spreadsheets/d/1JufsaeIWxurowg9yj8Sm4qAwz-jK7tI44MoiwJNJ6EI/edit?gid=229002792#gid=229002792\"},{\"group\":\"Nintendo Switch 2\",\"name\":\"Hogwarts Legacy\",\"url\":\"https://docs.google.com/spreadsheets/d/1VynzZd3oUC5mRRD26jBjQ04DdfwVp29qvXmw8UWxQBQ/edit?usp=sharing\"}]")
qs = '<div class="qs-directory">' + intro('MY QS SPREADSHEETS','My QS<br><em>Spreadsheets.</em>','These are the QuadStick controller profiles I use to play video games entirely with my mouth. Browse a game or platform and open the corresponding Google Sheet.')
qs += '<section class="section qs-copy-section"><div class="buy-note"><h2>Make your own copy before editing.</h2><p>Want to customize one of my QuadStick profiles? Open the spreadsheet in Google Sheets, select <strong>File → Make a copy</strong>, and edit your own version. Please don\'t request editing access to my original spreadsheets.</p></div></section>'
qs_groups = ['Xbox & game profiles','PC','Nintendo Switch','Nintendo Switch 2']
qs_thumbnails = {
 'Basic Xbox FPS Profile': 'xbox-basic',
 'GTA 6': 'gta-6',
 'GTA 5': 'gta-5',
 'Call of Duty': 'call-of-duty',
 'Fortnite': 'fortnite',
 'Battlefield 6': 'battlefield-6',
 'Arc Raiders': 'arc-raiders',
 'Halo': 'halo',
 'Star Wars Jedi Fallen Order': 'star-wars-jedi-fallen-order',
 'Star Wars Jedi Survivor': 'star-wars-jedi-survivor',
 'Star Wars Battlefront 2': 'star-wars-battlefront-2',
 'Star Wars Squadrons': 'star-wars-squadrons',
 'Star Wars Galactic Racer': 'star-wars-galactic-racer',
 'FIFA': 'fifa',
 '007 First Light': '007-first-light',
 'Overwatch': 'overwatch',
 'Forza 5': 'forza-5',
 'Hogwarts Legacy': 'hogwarts-legacy',
 'Nintendo Switch Profiles': 'nintendo-switch',
 'Nintendo Switch 2 Profiles': 'nintendo-switch-2',
}
for group in qs_groups:
 qs += '<section class="section qs-directory-section"><div class="section-heading"><h2>'+esc(group)+'</h2></div><div class="brand-grid">'
 for p in qs_profiles:
  if p['group'] != group: continue
  thumbnail = qs_thumbnails.get(p['name'])
  artwork = pic(f'qs-profiles/{thumbnail}', '', 'qs-thumbnail') if thumbnail else ''
  qs += (
   f'<article class="brand-card qs-profile-card">{artwork}<h3>{esc(p["name"])}</h3>'
   f'<a class="button qs-spreadsheet-link" href="{esc(p["url"])}" target="_blank" rel="noopener noreferrer" '
   f'aria-label="Open {esc(p["name"])} QuadStick spreadsheet in a new tab">'
   'View Spreadsheet</a></article>'
  )
 qs += '</div></section>'
qs += cta() + '</div>'

setup_products = [
 ('QuadStick FPS Game Controller', 'fps', 'QuadStick FPS mouth-operated controller',
  'I use the QuadStick FPS with Bluetooth and a narrow four-hole mouthpiece.',
  'https://www.quadstick.com/shop/quadstick-fps-game-controller', 'QuadStick'),
 ('Flexible Mounting Arm Kit', 'flexible-arm', 'Flexible mounting arm kit and clamp',
  'A flexible arm with a clamp for mounting to a table or wheelchair tubing.',
  'https://www.quadstick.com/shop/flexible-arm-kit', 'QuadStick'),
 ('Articulated Mounting Arm Kit', 'articulated-arm', 'Articulated mounting arm kit and clamp',
  'A two-section arm with hinged joints and a clamp for a table or wheelchair tubing.',
  'https://www.quadstick.com/shop/articulated-mounting-arm-kit', 'QuadStick'),
 ('Brook Wingman XB 2', 'wingman-xb2', 'Brook Wingman XB 2 USB adapter',
  'This is the adapter I use in my Xbox setup. I also use it on my PC so the QuadStick shows up as an Xbox controller instead of a keyboard and mouse. Brook lists the XB 2 for Xbox 360, original Xbox, and PC.',
  'https://www.amazon.com/dp/B0CQS8WP3L', 'Amazon'),
 ('Brook Wingman XE 2', 'wingman-xe2', 'Brook Wingman XE 2 USB adapter',
  'I use this adapter with a PlayStation-style QuadStick profile on my Nintendo Switch. Two buttons are swapped in my setup.',
  'https://www.amazon.com/dp/B0CQYKP4L1?linkCode=sl1&tag=quad08-20&linkId=ad7a7564f3f355f695f4a5ae4bdbcbe2&language=en_US&ref_=as_li_ss_tl', 'Amazon'),
 ('Extra Mouthpieces', 'mouthpieces', 'QuadStick replacement mouthpiece',
  'Extra QuadStick mouthpieces to keep as spares.',
  'https://www.quadstick.com/shop/extra-mouthpieces', 'QuadStick'),
 ('Hydrophobic Syringe Filters', 'filters', 'QuadStick PTFE hydrophobic syringe filter',
  'Spare PTFE hydrophobic filters from the QuadStick shop.',
  'https://www.quadstick.com/shop/ptfe-hydrophoic-syringe-filter-for-singleton', 'QuadStick'),
]
buy = intro('WHERE TO BUY A QUADSTICK', 'My <em>QuadStick Setup.</em>',
            'Here’s the controller, mounting hardware, and adapters I use to play games entirely with my mouth.')
buy += '<section id="my-quadstick-setup" class="section qs-setup" aria-label="My QuadStick equipment"><div class="brand-grid">'
for name, image, alt, description, url, store in setup_products:
 rel = 'noopener noreferrer sponsored' if 'tag=quad08-20' in url else 'noopener noreferrer'
 buy += (
  f'<article class="brand-card qs-setup-card">'
  f'{pic(f"quadstick-setup/{image}", alt, "qs-setup-photo")}'
  f'<h2>{esc(name)}</h2><p>{esc(description)}</p>'
  f'<a class="button qs-setup-link" href="{esc(url)}" target="_blank" rel="{rel}" '
  f'aria-label="View {esc(name)} on {store}">View on {store}</a></article>'
 )
buy += ('</div><p class="qs-setup-guide">'
        '<a class="text-link" href="https://quadstick.s3.amazonaws.com/documents/user_manual/um/connecting_to_consoles_and_pcs.htm">'
        'QuadStick Console &amp; PC Connection Guide</a></p></section>')
buy += ('<section class="section qmp-settings" aria-labelledby="qmp-heading">'
        '<h2 id="qmp-heading">My QuadStick Manager (QMP) Settings</h2>'
        '<div class="qmp-grid">')
qmp_screenshots = [
 ('Joystick Settings', 'qmp-joystick.png', 1359, 949,
  'QuadStick Manager controls for joystick range of motion and sensitivity'),
 ('Miscellaneous Settings', 'qmp-misc.png', 1791, 945,
  'QuadStick Manager settings for sip and puff thresholds, mouse speed, D-pad, Bluetooth, and USB'),
]
for heading, filename, width, height, alt in qmp_screenshots:
 path = f'/assets/quadstick-setup/{filename}'
 buy += (
  f'<a class="qmp-preview" href="{path}" data-image-preview="{esc(heading)}" '
  f'aria-label="Expand {esc(heading)}">'
  f'<img src="{path}" alt="{esc(alt)}" width="{width}" height="{height}" loading="lazy" decoding="async">'
  f'<span>{esc(heading)}</span></a>'
 )
buy += '</div></section>'
buy += f'''<section class="split qs-shop" aria-labelledby="qs-shop-heading">
<div class="device-image">{pic('quadstick', 'Front view of the QuadStick mouth-operated controller')}</div>
<div><h2 id="qs-shop-heading">Find the setup that fits you.</h2>
<p>The official QuadStick site has controller models, pricing, mounting options, compatibility details, and support.</p>
<p>The QuadStick helped me get back into gaming with my friends. I’m grateful to the people who made it possible.</p>
<a class="button secondary" href="https://www.quadstick.com/">Visit QuadStick.com</a></div></section>'''
buy += cta()
contact=intro('CONTACT ME','Let’s talk<br><em>gaming.</em>','Want to talk gaming, ask about my setup, or connect? Send me an email or find me on social.')+f'''<section class="contact-layout"><div class="contact-main"><p class="eyebrow">SAY HELLO</p><h2>My inbox is open.</h2><a class="email-link" href="mailto:cjsmann092@gmail.com">cjsmann092@gmail.com <span aria-hidden="true">↗</span></a><div class="discord"><div><p class="eyebrow">DISCORD USERNAME</p><strong>quadmann</strong></div><button class="button secondary" id="copy-discord">Copy username</button><span id="copy-status" role="status"></span></div></div><div class="social-list">'''+''.join(f'<a href="{url}"><span class="social-initial" aria-hidden="true">{name[0]}</span><div><h2>{name}</h2><p>@QuadMannGaming</p></div><span aria-hidden="true">↗</span></a>' for name,url in socials)+'</div></section><div class="contact-photo">'+pic('gaming-scene','QuadMann smiling in a colorful gaming scene')+'</div>'

style=intro('MY STYLE','Good games.<br><em>Great shirts.</em>', 'Gaming isn’t the only place I like to bring some personality. I love a good short-sleeve button-down, and a lot of you ask about the shirts I wear in my videos. Here are some of my looks—and where to find them when I can track them down.')
style+=f'''<section class="split style-feature"><figure class="style-photo">{pic('portrait','QuadMann wearing a colorful patterned short-sleeve button-down with his gaming controller')}<figcaption>A little personality, on and off the screen.</figcaption></figure><div><p class="eyebrow">PLAY WITH STYLE</p><h2>My go-to shops.<br>My kind of style.</h2><p>Bold patterns, bright colors, and a good short-sleeve button-down are part of my style. Start with my favorite places to shop below, and find a look that feels like you.</p><p>I’m also tracking down the exact shirts you’ve spotted in my videos. I’ll add individual styles as they’re confirmed. For now, these are the places I personally shop.</p>{button('Spot a shirt? Let me know','mailto:cjsmann092@gmail.com?subject=My%20Style%20shirt%20question',True)}</div></section><section class="style-note buy-note"><p class="eyebrow">SEEN SOMETHING YOU LIKE?</p><h2>Send me the video and timestamp.</h2><p>If a shirt caught your eye, tell me where you saw it. A video link and the time it appears will help me track down the right look.</p><a class="text-link" href="https://www.youtube.com/@QuadMannGaming">Find a look on my YouTube channel ↗</a></section>{cta()}'''


brands=[
 ('Bonobos','Colorful prints and short-sleeve button-ups with plenty of personality.','https://bonobos.com/shop/clothing/shirts/short-sleeve-shirts'),
 ('RSVLTS','Bold patterns and fandom-inspired designs that bring some fun to a button-down.','https://www.rsvlts.com/collections/short-sleeve-shirts'),
 ('Old Navy','Casual short-sleeve button-downs, from everyday colors to playful patterns.','https://oldnavy.gap.com/browse/men/button-downs?cid=1010005&sleeve-length=short-sleeve')
]
brand_section='<section class="section brand-section" aria-labelledby="shirt-shops"><p class="eyebrow">A SHOUT-OUT TO MY GO-TO BRANDS</p><h2 id="shirt-shops">Where I Get My Shirts</h2><p class="brand-intro">People often ask where I find my colorful short-sleeve button-downs. Bonobos, RSVLTS, and Old Navy are three of my go-to places. A big shout-out to these brands for making shirts that let me bring some personality to my everyday style—and my gaming videos.</p><div class="brand-grid">'
for i,(name,desc,url) in enumerate(brands,1):
 brand_section+=f'<article class="brand-card"><span class="brand-number" aria-hidden="true">0{i}</span><p class="eyebrow">SHORT-SLEEVE STYLE</p><h3>{name}</h3><p>{desc}</p>{button("Shop "+name,esc(url),True)}</article>'
brand_section+='</div><p class="small muted">Explore the brands’ collections here. Individual shirts from my videos will be added as their exact styles are confirmed.</p></section>'
style=style.replace('<section class="style-note buy-note">',brand_section+'<section class="style-note buy-note">')
faqs=[
 ('How were you injured?', 'When I was 18, during the summer between high school graduation and starting college, I sustained a C4–C5 spinal cord injury in a diving accident while on a mission trip on the island of Eleuthera in the Bahamas. I was flown to Jackson Memorial Hospital in Miami for surgery and later continued rehabilitation at the Shepherd Center in Atlanta.', 'Read My Story', '/my-story/'),
 ('Do you really have no hands?', 'I do have hands—they just don’t function because of the C4–C5 spinal cord injury I sustained in my diving accident. When I say I game with “no hands,” I mean I’m playing without using them. Instead, I use my mouth-operated QuadStick controller.', 'How the QuadStick Works', '/how-it-works/'),
 ('Where do you get your shirts?', 'Bonobos, RSVLTS, and Old Navy are three of my go-to places for colorful, stylish short-sleeve button-downs. I get a lot of questions about them, so I’ve started sharing more about my shirts on the My Style page.', 'Explore My Style', '/my-style/'),
 ('How did you build the LEGO sets behind you?', 'That’s a great question—and one I get a lot! Many of the LEGO sets behind me were built by my fiancé, friends, nephews, and other family members. They’ve had a big hand in putting the collection together!', '', ''),
 ('What do you enjoy outside of gaming?', 'I love movies, Star Wars, and TV shows. I’m also a sports fan, especially when it comes to the NFL. I’m a Carolina Panthers fan, so that’s who you’ll find me cheering for!', '', ''),
 ('What do you do for work?', 'I work in digital content, social media, and marketing for a healthcare practice. I’m also a licensed real estate agent with Cox Distinctive Properties LLC.', '', '')
]
faq=intro('GET TO KNOW ME','Frequently Asked<br><em>Questions</em>','A few things people often ask about my life, my setup, and what you see in my videos.')
faq+='<section class="faq-list" aria-label="Questions and answers">'
for i,(question,answer,label,url) in enumerate(faqs):
 faq+=f'<details class="faq-item" {"open" if i==0 else ""}><summary><h2>{esc(question)}</h2><span class="faq-indicator" aria-hidden="true"></span></summary><div class="faq-answer"><p>{esc(answer)}</p>'+ (f'<a class="text-link" href="{url}">{label} ↗</a>' if url else '') +'</div></details>'
faq+='</section><section class="closing"><div><p class="eyebrow">LET’S TALK</p><h2>Have another question?</h2><p>Send me a message—I’d love to hear from you.</p></div>'+button('Contact Me','/contact/')+'</section>'

def layout(title,url,body,description):
 nav=''.join(f'<a href="{u}" {"aria-current=\"page\"" if u==url else ""}>{t}</a>' for t,u in pages)
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} | QuadMann Gaming</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#29104d"><meta property="og:title" content="{esc(title)} | QuadMann Gaming"><meta property="og:description" content="{esc(description)}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/styles.css"><script src="/app.js" defer></script></head><body><a class="skip" href="#main">Skip to content</a><header class="site-header"><a class="brand" href="/" aria-label="QuadMann Gaming home"><img class="header-qmg" src="/assets/qmg-purple-emblem.png" alt="" width="320" height="302"><img class="header-logo" src="/assets/quadmann-purple-logo.png" alt="QuadMann Gaming" width="840" height="280"></a><button id="menu-toggle" class="menu-toggle" aria-expanded="false" aria-controls="main-nav">Menu <span aria-hidden="true">☰</span></button><nav id="main-nav" aria-label="Main navigation">{nav}</nav></header><main id="main" tabindex="-1">{body}</main><footer><div class="footer-top"><a class="brand" href="/">QUADMANN <span class="accent">GAMING</span></a><p>A different way to play. The same love for the game.</p></div><div class="footer-bottom"><span>© 2026 QuadMann Gaming</span><nav aria-label="Social links">{''.join(f'<a href="{u}">{n} ↗</a>' for n,u in socials)}<a href="mailto:cjsmann092@gmail.com">Email ↗</a></nav></div></footer><dialog id="media-dialog" aria-labelledby="dialog-title"><div class="dialog-top"><h2 id="dialog-title">Watch video</h2><button id="close-dialog" aria-label="Close media viewer">Close ×</button></div><div id="dialog-content"></div><div id="gallery-controls" hidden><button id="prev-photo">← Previous photo</button><p id="photo-counter" aria-live="polite"></p><button id="next-photo">Next photo →</button></div></dialog></body></html>'''
content=[('Home','/',home,'Meet QuadMann: gaming, competition, and a different way to play with a mouth-operated QuadStick.'),('My Story','/my-story/',story,'From growing up in Raleigh to finding competition again through gaming. Read the story behind QuadMann.'),('How the QuadStick Works','/how-it-works/',how,'See how QuadMann uses a mouth-operated QuadStick, with setup videos and game walkthroughs.'),('My QS Spreadsheets','/qs-spreadsheets/',qs,'Browse QuadMann Gaming mouth-operated QuadStick controller profiles for Xbox, PC, Nintendo Switch and Switch 2.'),('My Best Clips','/clips/',clips,'Watch QuadMann Gaming gameplay: Call of Duty, Halo, story-driven adventures, and more.'),('Where to Buy a QuadStick','/quadstick/',buy,'A thank-you to the people behind QuadStick, with a link to explore the official controllers and support.'),('My Style','/my-style/',style,'Colorful shirts and personal style from QuadMann Gaming. Follow along as the verified shirt collection takes shape.'),('FAQ','/faq/',faq,'Answers to common questions about QuadMann: gaming, shirts, LEGO, work, and life.'),('Contact Me','/contact/',contact,'Connect with QuadMann Gaming by email, YouTube, Instagram, TikTok, Twitch, or Discord.')]
for title,url,body,desc in content:
 folder=D/url.strip('/'); folder.mkdir(parents=True,exist_ok=True); (folder/'index.html').write_text(layout(title,url,body,desc),encoding='utf-8')
(D/'gallery.json').write_text(json.dumps([{'src':'/assets/'+n+'.webp','alt':a,'caption':c} for n,a,c in gallery]),encoding='utf-8')
(D/'videos.json').write_text(json.dumps({'checked':'2026-10-18','clips':videos,'tutorials':tutorials},indent=2),encoding='utf-8')
print(f'Built {len(content)} pages.')
