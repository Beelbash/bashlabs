# Builds ../index.html, every page of the site. Run it from this folder: python build.py (needs Pillow)
import re,html as html_
MARK=lambda hot=5,cls='mark':'<svg class="%s" viewBox="0 0 251 295" aria-hidden="true">%s</svg>'%(cls,''.join('<rect x="%g" y="%g" width="%g" height="59"%s/>'%(*r,' class="on"' if i==hot else '') for i,r in enumerate([(56,0,142),(198,59,53),(56,118,142),(198,177,53),(108,236,90),(0,236,56)])))
LOGO='<span class="logo">'+MARK()+'<span>ASH LABS</span></span>'
def layers(kind):
    o=''
    for i in (1,3,4,0,2,5):
        if kind=='hero':o+=f'<img class="bl b{i}" src="img/{"b" if i==5 else "w"}{i}.webp" alt="" width="1700" height="1200">'
        else:o+=f'<span class="bk"><img src="img/w{i}.webp" alt="" width="1700" height="1200"><img class="lit" data-b="{i}" src="img/b{i}.webp" alt="" width="1700" height="1200"></span>'
    return '<img class="sh" src="img/shadow.webp" alt="" width="1700" height="1200">'+o
P=[
('ipacio','iPacio','Bookkeeping, made simpler.','A clearer financial workspace for accounts, reports and daily business tasks.','Product experience, dashboard and workflow design','https://www.everydaycpa.com/ipacio',764,'the iPacio home screen with its assistant and shortcuts for receipts, spending, taxes and accounts'),
('ledgersync','LedgerSync','Smarter accounting, one workspace.','A connected workspace for reconciliation, bank feeds and month-end work.','Product design, financial workflow UX','https://ledgersync.com/',755,'the LedgerSync dashboard with month close, bank feeds and account mapping'),
('stackx','Stack X Group','A bold new digital presence.','A modern corporate experience focused on clarity, connection and services.','Web experience design, visual direction','https://website.stackxgroup.com/#/home',758,'the Stack X Group home page in black and gold, with its veteran-built, future-driven headline and illustrated team'),
('bookify','Bookify','Your whole business, one calm system.','A cleaner point-of-sale experience, with desktop onboarding and business operations.','Product design, desktop POS experience','https://stg-onboard.usebookify.com/',834,'the Bookify desktop sign-in screen'),
('capy7','CAPY7','Fleet owners meet trusted suppliers.','An Android-first marketplace for supplier discovery, quotes and messaging.','Marketplace UX, Android product design','https://capy7.com/',756,'the CAPY7 marketplace home page'),
('skuidpay','SkuidPay','Smarter automation for P2P merchants.','Payment confirmations, order management and transaction visibility for P2P trading.','Fintech UX, merchant dashboard','https://skuidpay.com/',762,'the SkuidPay app on a phone'),
]
S=[(5,'Product strategy','From big ideas to focused product plans.','A clear path from idea to execution.','other'),
(0,'Product and UI/UX design','Intuitive interfaces, clear journeys and scalable design systems.','Clear journeys, thoughtful interfaces and design systems that scale with the product.','design'),
(1,'Websites and development','Modern websites, apps and SaaS built to perform.','Modern sites, web apps and SaaS platforms, designed and developed by the same team.','web'),
(2,'Branding and identity','Memorable identities with a clear point of view.','Standout identities with a clear point of view, built to last.','brand'),
(3,'Motion and creative content','Motion, product visuals and launch storytelling.','Launch films, motion and memorable product visuals.','motion'),
(4,'AI and automation','Smarter workflows powered by practical AI.','Useful AI that takes the repetitive work out of business workflows.','ai')]
# 3D icons (icons.py), each drawn for what its card says
IC=lambda k,c='':f'<img class="ic {c}" src="img/ic-{k}.webp" alt="" width="216" height="216">'
SI={5:'strategy',0:'design',1:'web',2:'brand',3:'motion',4:'ai'}
H=lambda t,a,b,c='':f'<{t} class="big {c}"><span>{a}</span> <span class="blue">{b}</span></{t}>'
arrow='<svg class="ar" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
# each project is a block holding its real screen and an object that says what it does (wscenes.py); one of the six is blue, like the logo
OBJ={'ipacio':'stacks of coins','ledgersync':'two arrows circling a tick','stackx':'a stack of blocks','bookify':'a receipt printer and a bank card','capy7':'a delivery truck','skuidpay':'a phone showing a confirmed payment'}
def proj(p,full):
    k,n,l,d,r,u,h,alt=p;hot=' hot' if k=='bookify' else ''
    pic=f'<img src="img/ws-{k}.webp" alt="{alt[0].upper()+alt[1:]}, beside {OBJ[k]}" width="1320" height="840" loading="lazy">'
    if full:return f'<article class="row{hot}"><a class="pic" href="{u}" tabindex="-1">{pic}</a><div><h2>{n}</h2><p class="lead">{l}</p><p>{d}</p><ul class="tags">{"".join(f"<li>{t[0].upper()+t[1:]}</li>" for t in re.split(", | and ",r))}</ul><a class="btn{" white" if hot else ""}" href="{u}">Visit {n}</a></div></article>'
    return f'<a class="tile{hot}" href="{u}"><span class="pic">{pic}</span><span class="cap"><strong>{n}</strong><span>{l}</span></span>{STEP}</a>'
LG=[('ipacio','iPacio',446,156),('ledgersync','LedgerSync',430,93),('stackx','Stack X Group',431,92),('bookify','Bookify',460,138),('capy7','CAPY7',460,132),('skuidpay','SkuidPay',453,85),('kadsubeb','Kad-SUBEB Plus',410,160),('lgcare','LgCare',324,110),('washpro','WashPro',460,112),('patcoms','PATCOMS',460,93)]
def lw(w,h):  # equal optical area
    return round((9000*w/h)**.5)
logos=''.join(f'<li><img src="img/logo-{k}.webp" alt="{n}" width="{w}" height="{h}" style="width:{lw(w,h)}px"></li>' for k,n,w,h in LG)
POSE={
'laptop':'<div class="sit"><img class="m" src="img/mascot.webp" alt="The Bash Labs mascot in a blue hoodie, working on a laptop in a beanbag" width="1000" height="1073" loading="lazy"></div>',
'jump':'<div class="sit jump"><img src="img/pose-jump.webp" alt="The Bash Labs mascot jumping with both arms in the air" width="720" height="678" loading="lazy"></div>',
'lift':'<div class="sit lift"><img class="slab" src="img/slab.webp" alt="" width="760" height="387" loading="lazy"><img class="body" src="img/pose-lift.webp" alt="The Bash Labs mascot holding a big white block and a blue cube above its head" width="640" height="736" loading="lazy"></div>',
'relax':'<div class="sit relax"><img class="bench" src="img/bench.webp" alt="" width="760" height="327" loading="lazy"><img class="body" src="img/pose-relax.webp" alt="The Bash Labs mascot sitting on a white block with a mug" width="520" height="843" loading="lazy"></div>'}
cta=lambda a,b,t,pose:f'''<section class="cta sky"><div class="wrap"><div>{H('h2',a,b)}<p class="lead">{t}</p><a class="btn" href="#contact">Start a project</a></div>{POSE[pose]}</div></section>'''
# every button is two blocks, like a row of the logo: a long one with the words and a square with an arrow built from small squares
STEP='<span class="bt" aria-hidden="true"><svg viewBox="0 0 12 20">'+''.join(f'<path d="M{x} {y}h4v4h-4z"/>' for x,y in((0,0),(4,4),(8,8),(4,12),(0,16)))+'</svg></span>'
STEP_ICON=STEP[STEP.index('<svg'):STEP.index('</svg>')+6]
steps=[('Discover','Research and strategy','We find the real problem before anyone draws a screen.','A magnifying glass finding a problem in a page of research'),('Design','Experience and identity','We lay out the pieces and make every interaction count.','A pencil laying out a screen'),('Build','Development and testing','We put it together and bring the vision to life.','A window of code beside a gear with a tick'),('Scale','Launch and growth','We improve what matters most, and grow from there.','A rocket taking off beside rising blocks')]
# Social icons: Tabler Icons (MIT)
ICON={'Instagram': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10"/><path d="M8.5 12a3.5 3.5 0 1 0 7 0a3.5 3.5 0 0 0 -7 0"/><path d="M17 7v.01"/></svg>', 'LinkedIn': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 11v5"/><path d="M8 8v.01"/><path d="M12 16v-5"/><path d="M16 16v-3a2 2 0 1 0 -4 0"/><path d="M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10"/></svg>', 'GitHub': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 19c-4.3 1.4 -4.3 -2.5 -6 -3m12 5v-3.5c0 -1 .1 -1.4 -.5 -2c2.8 -.3 5.5 -1.4 5.5 -6a4.6 4.6 0 0 0 -1.3 -3.2a4.2 4.2 0 0 0 -.1 -3.2s-1.1 -.3 -3.5 1.3a12.3 12.3 0 0 0 -6.2 0c-2.4 -1.6 -3.5 -1.3 -3.5 -1.3a4.2 4.2 0 0 0 -.1 3.2a4.6 4.6 0 0 0 -1.3 3.2c0 4.6 2.7 5.7 5.5 6c-.6 .6 -.6 1.2 -.5 2v3.5"/></svg>', 'X': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4l11.733 16h4.267l-11.733 -16l-4.267 0"/><path d="M4 20l6.768 -6.768m2.46 -2.46l6.772 -6.772"/></svg>', 'Website': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M3.6 9h16.8"/><path d="M3.6 15h16.8"/><path d="M11.5 3a17 17 0 0 0 0 18"/><path d="M12.5 3a17 17 0 0 1 0 18"/></svg>'}
IN='https://www.linkedin.com/in/'
SOCIAL={'tbi':[('LinkedIn',IN+'bashir-ibrahim-a605aa255/'),('GitHub','https://github.com/Beelbash'),('X','https://x.com/BashirI74692251')],
 'tua':[('LinkedIn',IN+'umarrg'),('GitHub','https://github.com/umarrg'),('X','https://x.com/umarabox')],
 'tua2':[('LinkedIn',IN+'ubaidullahi-abdullahi-53159a258'),('GitHub','https://github.com/Kingkuta080')],
 'tuh':[('LinkedIn',IN+'usman-hussaini-galadima-a036b1268')]}
def social(k,n,h):
    where=lambda t:f"{n}'s website" if t=='Website' else f'{n} on {t}'
    return '<div class="ig">'+''.join(f'<a href="{u}" target="_blank" rel="noopener" title="{t}" aria-label="{where(t)}">{ICON[t]}</a>' for t,u in [('Instagram',f'https://www.instagram.com/{h}/')]+SOCIAL[k])+'</div>'
FAQ=[('What do you work on?','Product design, websites, SaaS, branding, motion and AI automation.'),
('Can you design and develop?','Yes. The same team designs the product and builds it, so nothing gets lost in a handover.'),
('Who will work on my project?','The four of us. Bashir leads product strategy, Umar and Ubaidullah handle development, and Usman designs the experience.'),
('How does a project run?','In four steps. We find the real problem, lay out the design, build and test it, then launch and keep improving it.'),
('Can you improve a product we already have?','Yes. We shape new ideas from the earliest sketches, and we improve products that are already in use.'),
('What do you build with?','We design in Figma and build with tools such as React, Next.js, TypeScript, Node.js and Python.'),
('Do you work internationally?','Yes. We are based in Kaduna State, Nigeria, and collaborate with clients and teams worldwide.'),
('How do we get started?','Send the project form or call us. Tell us your goals, your timeline and what you need help with, and we will get back to you.')]
FAQS=''.join(f'<details name="faq"{" open" if not i else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))
ADDR='No. 42B Gobarao Road, Unguwan Rimi GRA, Kaduna, Nigeria'
# how to reach the studio: shown in both contact sections
FIND=f'<address class="find"><a href="tel:+2348032617518">{IC("phone")}<span>Call us</span><strong>+234 803 261 7518</strong></a><div class="place">{IC("pin")}<span>Find us at</span><strong>{ADDR}</strong></div></address>'
enq=lambda x:f'''<form class="enq" novalidate>
<div class="two"><div><label for="{x}f-name">Your name</label><input id="{x}f-name" name="name" autocomplete="name" required><p class="err" id="{x}e-name"></p></div><div><label for="{x}f-email">Email address</label><input id="{x}f-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"><p class="err" id="{x}e-email"></p></div></div>
<fieldset><legend>What can we help with?</legend>{''.join(f'<input type="checkbox" id="{x}n-{k}" name="need" value="{v}"><label for="{x}n-{k}">{v}</label>' for k,v in [('design','Product design'),('web','Web development'),('brand','Branding'),('motion','Motion and content'),('ai','AI and automation'),('other','Something else')])}</fieldset>
<label for="{x}f-msg">Tell us about your project</label><textarea id="{x}f-msg" name="msg" rows="4" required placeholder="What are you building, and what do you hope to achieve?"></textarea><p class="err" id="{x}e-msg"></p>
<button class="btn" type="submit">Send project enquiry</button><p class="fine">We only use this to reply. Please don’t share passwords.</p><p class="note" role="status"></p></form>'''
from PIL import Image as _I
ini=lambda k:_I.open(f'../img/{k}.webp').size
PHOTO={k:f'<img class="ph" src="img/{f}.webp" alt="{n}" width="680" height="720" loading="lazy">' for k,f,n in (('tbi','bashir-team','Bashir Ibrahim Sa’idu'),('tua','umar','Umar Abubakar'),('tua2','ubaid','Ubaidullah Abdullahi'),('tuh','usman','Usman Hussaini Galadima'))}
TEAM=[('tbi','Bashir Ibrahim Sa’idu','Founder &amp; CEO','Team Lead &amp; Product Strategy','bash_uiux'),('tua','Umar Abubakar','Co-founder &amp; CTO','Full Stack Engineering &amp; Technology','umarrg_'),('tua2','Ubaidullah Abdullahi','Web Developer','Web Development &amp; Frontend Engineering','ubaidullah_the_third'),('tuh','Usman Hussaini Galadima','UI/UX Designer','Product Design &amp; User Experience','galadima_uiux')]

# reasons to choose us: icon, title, short line (Home), full line (page)
WHY=[('people','You talk to the makers','The four people you meet are the four who build it.','The four people you meet are the four who design and build your product.'),
('joined','Design and code together','One team does both, so nothing gets lost.','One team does both, so nothing gets lost in a handover and the details survive into the finished product.'),
('target','The problem comes first','We find what is in the way before we draw.','We find out what is really in the way before anyone draws a screen. Then every decision has a reason.'),
('money','We know money products','Four of our six projects handle it.','Bookkeeping, accounting, point of sale and payments. Four of our six selected projects help people handle money.'),
('ai','AI where it helps','It takes away the repetitive work.','We use AI to take repetitive work out of a business, and leave it out where it adds nothing.'),
('grow','Launch is not the end','We improve what matters most.','After launch we improve what matters most, and the product grows from there.')]
# AI chat (chat.js): what the assistant knows is taken from the same lists as the pages
import json
PHONE='+234 803 261 7518'
KNOW='\n'.join(['Bash Labs is an independent digital studio in Kaduna State, Nigeria. Tagline: Design. Build. Scale. It works with founders, startups and growing teams worldwide.','Address: '+ADDR+'.','Phone: '+PHONE+'. Instagram: bashlabs_. The project form is on the Contact page.',
'Services: '+' '.join(f'{x[1]}: {x[3]}' for x in S),'Selected work: '+' '.join(f'{x[1]}: {x[3]} ({x[4]})' for x in P),
'Team: '+'; '.join(f'{html_.unescape(n)}, {html_.unescape(r)} ({html_.unescape(d)})' for _,n,r,d,_h in TEAM),'Tools: Figma, FigJam, Adobe XD, Canva, Spline, Claude, JavaScript, TypeScript, Python, React, Next.js, Node.js, Tailwind CSS.']+['Why choose Bash Labs: '+' '.join(f'{x[1]}: {x[3]}' for x in WHY)]+[f'Q: {q} A: {a}' for q,a in FAQ])
A=dict(FAQ)
SHORT=[['why|choose|better|different','You work with the four people who design and build your product, in one team, and we start from the real problem.\\nGO:choose'],['price|cost|how much|budget|quote|charge','It depends on what you need, and I do not have prices here. Tell us about the project and the team will get back to you.\nGO:contact'],
['who |team|people|founder|developer',A['Who will work on my project?']+'\nGO:about'],['how long|process|steps|project run|timeline',A['How does a project run?']+'\nGO:contact'],
['improve|redesign|existing|already',A['Can you improve a product we already have?']+'\nGO:contact'],['work|portfolio|projects|clients|examples','We have worked on iPacio, LedgerSync, Stack X Group, Bookify, CAPY7 and SkuidPay.\nGO:work'],
['tool|stack|react|tech|figma',A['What do you build with?']+'\nGO:services'],['where|location|address|office|visit','We are at '+ADDR+'.\nGO:contact'],['based|country|international|worldwide|abroad',A['Do you work internationally?']],
['phone|call|number|contact|email|reach|whatsapp','Call us on '+PHONE+', or send the project form.\nGO:contact'],['start|begin|hire|new project','Send the project form or call us on '+PHONE+'. Tell us your goals, your timeline and what you need help with.\nGO:contact'],
['do you do|service|design|build|develop|website|app|brand|motion| ai ','We do product strategy, product and UI/UX design, websites and apps, branding, motion, and AI automation.\nGO:services'],['^(hi|hey|hello|good )','Hello! Ask me about our work, our services or how to start a project.']]
CHAT=f'''<aside class="chat" aria-label="Chat"><button class="ask" type="button" aria-expanded="false" aria-controls="chat-panel"><img src="img/pose-peek.webp" alt="" width="760" height="492"><span>Ask us</span></button>
<div class="panel" id="chat-panel" role="dialog" aria-labelledby="chat-title" tabindex="-1" hidden><div class="lean"><h2 id="chat-title"><span>Ask us</span> <span class="blue">anything.</span></h2><p>I am the Bash Labs AI assistant.</p><img src="img/pose-peek.webp" alt="" width="760" height="492"><button class="shut" type="button" aria-label="Close chat"></button></div>
<div class="log" role="log" aria-live="polite" tabindex="0" aria-label="Messages"><p class="them">Hello! Ask me about our work, our services or how to start a project.</p></div>
<div class="starters"><button type="button">What do you do?</button><button type="button">Who is on the team?</button><button type="button">How do I start a project?</button></div>
<form novalidate><label class="sr" for="chat-q">Your question</label><input id="chat-q" type="text" autocomplete="off" maxlength="1000" placeholder="Type your question" enterkeyhint="send"><button type="submit" aria-label="Send or stop">{STEP_ICON}</button></form>
<p class="small-print">AI can get things wrong. Please don’t share passwords.</p></div></aside>
<script type="application/json" id="facts">{json.dumps(dict(know=KNOW,short=SHORT,phone=PHONE),ensure_ascii=False).replace('<','\\u003c')}</script>'''

# tool marks: Simple Icons (CC0) and Lobe Icons (MIT); the two without a public mark get a block from our logo
SVG=lambda f:re.search(r'<path.*</svg>',open('tool-marks/'+f.split('/')[-1]).read(),re.S)[0][:-6]
V='package/icons/';V9='v9/package/icons/'
T1=[('Figma and FigJam',V+'figma'),('Adobe XD',V9+'adobexd'),('Canva',V9+'canva'),('Spline',0),('Magic Patterns',0),('Jira',V+'jira'),('Notion',V+'notion'),('Make',V+'make'),('Claude',V+'claude'),('Lovable','lobe/package/icons/lovable')]
T2=[('JavaScript',V+'javascript'),('TypeScript',V+'typescript'),('HTML5',V+'html5'),('CSS3',V+'css'),('Python',V+'python'),('React',V+'react'),('Next.js',V+'nextdotjs'),('Node.js',V+'nodedotjs'),('Tailwind CSS',V+'tailwindcss'),('GitHub',V+'github')]
chips=lambda T:'<ul class="chips">'+''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{SVG(f+".svg") if f else '<path class="on" d="M4 4h16v16H4z"/>'}</svg>{n}</li>' for n,f in T)+'</ul>'
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Bash Labs website</title>
<meta name="description" content="Bash Labs is an independent digital product studio. We design, build and scale websites, SaaS products, brands and experiences.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#C4E3FF">
<link rel="icon" href="favicon/favicon.ico" sizes="32x32">
<link rel="icon" type="image/svg+xml" href="favicon/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="favicon/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon/favicon-16.png">
<link rel="apple-touch-icon" href="favicon/apple-touch-icon.png">
<link rel="preload" href="fonts/space-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="bar"><a href="#home" aria-label="Bash Labs home">{LOGO}</a>
<nav id="nav" aria-label="Main"><a href="#home">Home</a><a href="#services">Services</a><a href="#work">Work</a><a href="#choose">Choose us</a><a href="#about">About</a></nav>
<a class="btn small" href="#contact">Let’s talk</a>
<button id="menu" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i><i></i></button></div></header>
<main id="main" tabindex="-1">

<div class="view" data-view="home">
<section class="hero sky"><div class="wrap">
<div class="say"><h1 class="big" tabindex="-1"><span>We design.</span> <span class="blue">We build. We scale.</span></h1>
<p class="lead">We turn bold ideas into <strong>brands, digital products and experiences</strong> built to grow.</p>
<div class="acts"><a class="btn" href="#contact">Start a project</a><a class="btn ghost" href="#work">See our work</a></div></div>
<div class="scene"><svg class="wires" aria-hidden="true"></svg>
<div class="side"><div class="card" data-to="0.17,0.40"><h2>What we do</h2><ul>{''.join(f'<li>{IC(b)}{n}</li>' for b,n in (('design','Product and UI/UX'),('web','Web and app development'),('brand','Brand identity')))}</ul></div>
<div class="card dark" data-to="0.05,0.66">{IC("quote")}<p>Good design makes the complex feel simple.</p></div></div>
<div class="seat"><img class="cb" src="img/cube-blue.webp" alt="" width="218" height="253"><img class="cw" src="img/block-white.webp" alt="" width="322" height="250"><img class="m" src="img/mascot.webp" alt="The Bash Labs mascot in a blue hoodie, working on a laptop in a beanbag" width="1000" height="1073"></div>
<div class="side r"><div class="card" data-to="0.86,0.50">{IC("idea","top")}<h2>Ideas made real</h2><p class="path"><span>Strategy</span><span>Design</span><span>Build</span></p></div>
<div class="card" data-to="0.93,0.66">{IC("ai","top")}<h2>AI and automation</h2><p>Smarter workflows powered by practical AI.</p></div></div></div>
</div></section>
<section class="clients" aria-label="Clients we have worked with"><div class="strip"><div class="belt"><ul>{logos}</ul>{('<ul aria-hidden="true">'+re.sub(r'alt="[^"]*"','alt=""',logos)+'</ul>')*2}</div></div></section>
<section class="work"><div class="wrap"><div class="head">{H('h2','The work','speaks.')}<p class="lead">Product design, financial technology and digital experiences we have helped shape.</p></div>
<div class="grid">{''.join(proj(p,0) for p in P)}</div><a class="btn ghost" href="#work">Read about each project</a></div></section>
<section class="serv sky"><div class="wrap">{H('h2','Every big idea','needs a good team.','long')}
<div class="cols"><div class="blocks" aria-hidden="true">{layers('serv')}</div>
<ul class="pick">{''.join(f'<li><button type="button" data-b="{b}" aria-pressed="{"true" if b==5 else "false"}">{IC(SI[b])}<strong>{n}</strong><span>{d}</span></button></li>' for b,n,d,_,_ in S)}</ul></div></div></section>
<section class="proc"><div class="wrap">{H('h2','Think big.','Make it real.')}
<ol>{''.join(f'<li><img src="img/p{i+1}.webp" alt="{a}" width="1000" height="760" loading="lazy"><h3>{n}</h3><p class="role">{r}</p><p>{d}</p></li>' for i,(n,r,d,a) in enumerate(steps))}</ol></div></section>
<section class="navy made"><div class="wrap duo"><div>{H('h2','Good ideas.','Made real.')}<p class="lead">We are an independent digital studio bringing design, development, branding and practical AI together to create useful, thoughtful products.</p><a class="btn white" href="#about">Get to know us</a></div><img src="img/made.webp" alt="A light bulb, a row of blocks, and the website and app they become" width="1215" height="616" loading="lazy"></div></section>
<section class="why sky"><div class="wrap duo"><div>{H('h2','Why','choose us?')}<p class="lead">You get a dedicated team that thinks, designs and builds as one.</p><a class="btn" href="#choose">All six reasons</a></div>
<ul class="stair">{''.join(f'<li>{IC(k)}<div><h3>{t}</h3><p>{a}</p></div></li>' for k,t,a,_ in WHY[:4])}</ul></div></section>
<section class="faq"><div class="wrap duo"><div>{H('h2','Got','questions?')}<p class="lead">If yours is not here, ask us directly.</p><a class="btn" href="#contact">Ask a question</a></div><div>
{FAQS}</div><div class="peek"><img src="img/pose-peek.webp" alt="The Bash Labs mascot peeking over the edge" width="760" height="492" loading="lazy"></div></div></section>
<section class="reach sky"><div class="wrap duo"><div>{H('h2','Have something','ambitious?')}<p class="lead">Share your goals, your timeline and what you need help with. We will review your enquiry and get back to you.</p>{FIND}{POSE['jump']}</div>
{enq('h')}</div></section>
</div>

<div class="view" data-view="work" hidden>
<section class="page sky"><div class="wrap"><h1 class="big" tabindex="-1"><span>Work that</span> <span class="blue">works.</span></h1><p class="lead">Six digital products and experiences, each with a job to do.</p></div></section>
<section class="rows"><div class="wrap">{''.join(proj(p,1) for p in P)}</div></section>
{cta('Your project','goes here.','Share your goals and we will take it from there.','lift')}
</div>

<div class="view" data-view="services" hidden>
<section class="page sky"><div class="wrap"><h1 class="big" tabindex="-1"><span>Design. Build.</span> <span class="blue">Scale.</span></h1><p class="lead">Design, technology and creativity in one place.</p></div></section>
<section class="list"><div class="wrap">{''.join(f'<a href="#contact" data-need="{k}">{IC(SI[b])}<div><h2>{n}</h2><p>{d}</p><span class="link">Discuss a project</span></div>{STEP}</a>' for b,n,_,d,k in S)}</div></section>
<section class="tools navy"><div class="wrap duo"><div>{H('h2','Our creative','stack.')}</div><div><h3>Design, planning and AI</h3>{chips(T1)}<h3>Languages and frameworks</h3>{chips(T2)}</div></div></section>
{cta('Have something','ambitious?','Tell us about the idea and we will help you build it.','relax')}
</div>

<div class="view" data-view="about" hidden>
<section class="page sky"><div class="wrap"><h1 class="big" tabindex="-1"><span>Focused studio.</span> <span class="blue">Big ideas.</span></h1><p class="lead">An independent studio of designers and engineers.</p></div></section>
<section class="team"><div class="wrap"><div class="head">{H('h2','Meet','the team.')}<p class="lead">Four people who design, build and look after the work together.</p></div>
<ul>{''.join(f'<li><div class="pt">{PHOTO[k]}<img class="ini" src="img/{k}.webp" alt="" width="{ini(k)[0]}" height="{ini(k)[1]}"></div><h3>{n}</h3><p class="job">{j}</p><p class="role">{d}</p>{social(k,n,h)}</li>' for k,n,j,d,h in TEAM)}</ul></div></section>
<section class="founder navy"><div class="wrap duo"><img src="img/bashir.webp" alt="Bashir Ibrahim Sa’idu, Founder and CEO of Bash Labs" width="806" height="1008" loading="lazy"><div>{H('h2','Built with','vision.')}<p class="lead"><strong>Bashir Ibrahim Sa’idu (Bash UI/UX)</strong> is the founder of <strong>Bash Labs</strong>, a technology company focused on building meaningful digital products and solutions.</p><div class="bio"><p>A multidisciplinary product designer, entrepreneur, and technology educator, he works at the intersection of design, technology, and innovation, transforming complex ideas into intuitive experiences and scalable products.</p><p>His experience spans fintech, SaaS, AI, and digital transformation, having collaborated with international clients and companies to design and deliver impactful digital solutions.</p><p>Beyond product development, he is passionate about technology education, empowering others with digital skills, and building solutions that solve real world problems.</p></div><a class="btn white" href="#contact">Work with us</a></div></div></section>
<section class="who"><div class="wrap duo"><div><h2 class="mid">Beautiful design should do more than look impressive.</h2></div>
<div class="prose"><p>We help founders, startups and growing teams turn a vision into something people can use, enjoy and trust.</p><p>Good design should make complex things simple, support real business goals and stay useful as a product grows.</p><p>So we start with the people behind the product and the problem worth solving. Then we carry the same care through strategy, interface, code and launch, whether we are shaping something from its earliest sketches or improving what already exists.</p></div></div>
<div class="wrap"><div class="nap"><img src="img/pose-nap.webp" alt="The Bash Labs mascot asleep on its front" width="900" height="381" loading="lazy"></div><dl class="drive"><div>{IC("clarity")}<dt>Clarity first</dt><dd>Make the complex feel simple.</dd></div><div>{IC("craft")}<dt>Craft matters</dt><dd>Every detail has a purpose.</dd></div><div>{IC("works")}<dt>Built to work</dt><dd>Ideas should become useful products.</dd></div></dl></div></section>
{cta('Let us build','something good.','Tell us what you are working on.','laptop')}
</div>

<div class="view" data-view="choose" hidden>
<section class="page sky"><div class="wrap"><h1 class="big" tabindex="-1"><span>Why</span> <span class="blue">choose us?</span></h1><p class="lead">You get a dedicated team that thinks, designs and builds as one.</p></div></section>
<section class="six"><div class="wrap"><ul>{''.join(f'<li{" class=hot" if k=="target" else ""}>{IC(k)}<div><h2>{t}</h2><p>{d}</p></div></li>' for k,t,_,d in WHY)}</ul></div></section>
<section class="seen navy"><div class="wrap"><div class="head">{H('h2','See it','in the work.')}<p class="lead">Three products that help people handle money with less effort.</p></div><div class="grid">{''.join(proj(p,0) for p in P if p[0] in ('ledgersync','bookify','skuidpay'))}</div><a class="btn white" href="#work">See all our work</a></div></section>
{cta('Ready to','choose us?','Tell us what you want to build.','lift')}
</div>

<div class="view" data-view="contact" hidden>
<section class="page sky talk"><div class="wrap duo"><div><h1 class="big" tabindex="-1"><span>Let’s</span> <span class="blue">talk.</span></h1><p class="lead">Share your goals, your timeline and what you need help with. We will review your enquiry and get back to you.</p>{FIND}<img src="img/mascot.webp" alt="" width="1000" height="1073"></div>
{enq('')}</div></section>
</div>
</main>
<footer><div class="wrap"><div class="ft"><a href="#home" aria-label="Bash Labs home">{LOGO}</a><nav aria-label="Footer"><a href="#home">Home</a><a href="#services">Services</a><a href="#work">Work</a><a href="#choose">Choose us</a><a href="#about">About</a><a href="#contact">Contact</a><a href="https://www.instagram.com/bashlabs_/">Instagram</a></nav></div>
<p class="tag"><span>Design.</span> <span>Build.</span> <span>Scale.</span></p>
<div class="legal"><address><a href="tel:+2348032617518">{IC("phone")}+234 803 261 7518</a><span class="place">{IC("pin")}{ADDR}</span></address><p>© 2026 Bash Labs Solutions Services</p></div></div></footer>
{CHAT}
<script src="site.js"></script><script src="chat.js"></script>
<script src="gsap.min.js"></script><script src="ScrollTrigger.min.js"></script><script src="motion.js"></script><script src="mascot-art.js"></script><script src="mascot.js"></script><script src="toss.js"></script>
</body></html>'''
html=re.sub(r'(<(a|button) class="btn[^>]*>)([^<]*)(</\2>)',lambda m:f'{m[1]}<span class="bl">{m[3]}</span>{STEP}{m[4]}',html)
open('../index.html','w').write(html)
