from pathlib import Path
import html,json
root=Path(__file__).resolve().parents[1]/'docs'
BASE='https://app.yangmingjiuha.xyz'
NAV=[('/courses/','AI 实操'),('/works/','App 作品'),('/media/','自媒体'),('/story/','关于我'),('/plan/','实践方法'),('https://yangmingjiuha.xyz/','公司主页')]
def esc(s):return html.escape(s,quote=True)
def nav(path='/'):return '<header class="wrap nav"><a class="brand" href="/"><img src="/assets/sun.svg" width="44" height="44" alt="">阳明老伙计</a><nav aria-label="主导航">'+''.join(f'<a href="{u}"'+(' class="nav-cta" aria-current="page"' if (path==u or (u.startswith('/') and path.startswith(u)) or (path=='/workbench/' and u=='/plan/')) else '')+f'>{t}</a>' for i,(u,t) in enumerate(NAV))+'</nav></header>'
def footer():return '<footer class="wrap footer"><span>© 2026 阳明九哈科技 · 阳明老伙计</span><span><a href="/story/">关于我</a> · <a href="https://yangmingjiuha.xyz/">公司官网</a></span></footer>'
def write(path,title,desc,body):
 url=BASE+path; f=root/((path.strip('/')+'/') if path.strip('/') else '')/'index.html';f.parent.mkdir(parents=True,exist_ok=True)
 data={'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'url':url,'inLanguage':'zh-CN','isPartOf':{'@type':'WebSite','name':'阳明老伙计','url':BASE+'/'}}
 f.write_text(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}｜阳明老伙计</title><meta name="description" content="{esc(desc)}"><meta property="og:title" content="{esc(title)}｜阳明老伙计"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><link rel="canonical" href="{url}"><link rel="icon" href="/assets/sun.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css"><script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head><body>{nav(path)}<main>{body}</main>{footer()}</body></html>''',encoding='utf-8')
def button(u,t,primary=False):return f'<a class="button{" primary" if primary else ""}" href="{u}">{t}</a>'
def intro(tag,h,desc):return f'<section class="wrap intro"><p class="eyebrow">{tag}</p><h1>{h}</h1><p>{desc}</p><a class="back" href="/">返回首页</a></section>'
def band(h,tag,body,theme='paper'):return f'<section class="band {theme}"><div class="wrap"><div class="section-head"><h2>{h}</h2><span class="eyebrow">{tag}</span></div>{body}</div></section>'
def cards(items,two=False):
 return '<div class="grid'+(' two' if two else '')+'">'+''.join(f'<a class="card {c}" href="{url}"><span class="mini">{label}</span><h3>{title}</h3><p>{desc}</p><span class="arrow">查看详情 ↗</span></a>' for title,desc,label,url,c in items)+'</div>'
APPS=[
 ('FocusLock','专注锁定，屏蔽分心的 App 和网站。','iPhone · iPad','focuslock','https://apps.apple.com/us/app/focuslock-app-blocker/id6781309683'),
 ('X自主 · LifeLog','记录生活、重要日子与专注时间，把每天留下来。','iPhone','lifelog','https://apps.apple.com/us/app/lifelog-countdown-journal/id1610261169'),
 ('DeepCleanup','找出重复照片、截图和大视频，确认后清理。','iPhone · iPad','deepcleanup-ios','https://apps.apple.com/us/app/deepcleanup-photo-cleaner/id6777354576'),
 ('DuoCue · 双拍','前后摄像头与提词，方便记录和表达。','iPhone','duocue','https://apps.apple.com/us/app/duocue/id6800287692'),
 ('RatePilot','比较汇率和不同地区 App Store 定价。','iPhone · iPad','ratepilot','https://apps.apple.com/us/app/ratepilot-fx-pricing/id6782362394'),
 ('DeepCleanup for Mac','查看磁盘空间，清理不再需要的文件。','Mac','deepcleanup-mac','https://apps.apple.com/us/app/deepcleanup/id6777946333?mt=12'),
 ('LongShot','把多张截图或滚屏录制拼成长图。','iPhone','longshot','https://apps.apple.com/us/app/longshot-screenshot-stitch/id6745420963'),
 ('Stamp Studio','直接在 PDF 上签名、盖章并导出文档。','iPhone · iPad','stamp-studio','https://apps.apple.com/br/app/stamp-studio/id6790093959'),
 ('X自主倒计时','在菜单栏专注计时，记录每次任务。','Mac','x-autonomy-countdown','https://apps.apple.com/us/app/x%E8%87%AA%E4%B8%BB%E5%80%92%E8%AE%A1%E6%97%B6/id6504705716?mt=12')]
def appcards(apps):
 return '<div class="grid">'+''.join(f'<a class="card" href="{esc(url)}" target="_blank" rel="noopener noreferrer"><div class="app-head"><img src="/assets/icons/{icon}.webp" width="60" height="60" alt=""><div><h3>{name}</h3><div class="small">{device}</div></div></div><p>{desc}</p><span class="arrow">App Store ↗</span></a>' for name,desc,device,icon,url in apps)+'</div>'
GUIDES=[
 ('手机搭建第一个 AI 知识库','不用电脑，把学到的资料整理起来，下次有问题能真正用上。','小白入门','/courses/ai-agent-workflow/','mint'),
 ('用 AI 做第一个 App','从一个小需求开始，逐步完成可运行的产品。','实操系列','/courses/ai-ios-app/','blush'),
 ('把 AI 用到日常工作','用手机做一件小事，记录可复用的方法与真实结果。','工作效率','/courses/one-person-company-ip/','sky'),
 ('FocusLock：给专注留一点时间','从一个日常问题开发自己的产品。','产品实践','/courses/focuslock-case/','butter')]
hero='<section class="wrap hero"><div class="hero-copy"><p class="eyebrow">Hello, I’m Yangming!</p><h1>陪 AI 小白，<br>一起做成<em>一件小事。</em></h1><p>我是阳明老伙计，10 年以上 iOS 开发经验，现在创立阳明九哈科技。分享 AI 实操、独立 App 开发和创业成长，把学到的东西真正用出来。</p><div class="buttons">'+button('/courses/','开始 AI 实操',True)+button('/works/','看看我的 9 款 App')+'</div></div><div class="hero-art"><img src="/assets/studio.webp" width="1220" height="915" alt="手绘小猫与电脑"><span class="badge">Make it real.</span></div></section>'
home=hero+band('从一件马上能用的小事开始','Learn by doing',cards(GUIDES[:3]),'mint')+band('我正在做的产品','My Apps',appcards(APPS[:3])+'<div class="buttons">'+button('/works/','查看全部 9 款 App')+'</div>')+band('两个账号，两种记录','Two journeys',cards([('阳明老伙计｜AI 实操','陪 AI 小白解决一个真实的小问题，用手机也能开始。','主账号','/media/','paper'),('阳明知行路｜成长记录','从零练表达、读书、行动，记录每天学到和做到的事。','成长账号','/story/','paper')],True),'sky')
write('/','AI 实操与个人作品','陪 AI 小白用 AI 做成一件马上能用的小事，分享独立 App、创业与成长。',home)
write('/courses/','AI 实操','手机知识库、AI App 开发和可复用的日常 AI 实践。',intro('Learn by doing','<em>AI</em> 实操，<br>先做一件小事。','不从一堆工具名词开始，从真实问题开始。这里整理我已经做过和持续验证的公开实操方向，不是付费课程承诺。')+band('可跟着做的方向','Start here',cards(GUIDES),'mint'))
details={
 'ai-agent-workflow':('手机搭建第一个 AI 知识库','把收藏和笔记变成以后随时能找到、用到的知识。',['选一个自己今天就需要解决的问题。','用手机记录、提取有价值的信息。','把整理后的要点存进自己的知识库，并用一个实际问题检验能否找回来。','下一次用到它时，补充踩坑、操作步骤和结果。'],'验收：不用重新到处找资料，能从自己的知识库找回并应用。'),
 'ai-ios-app':('用 AI 做第一个 App','从一个具体小需求开始，不急着做一整套复杂系统。',['先确定一个真实场景和一个核心功能。','让 AI 帮忙写出最小版本，运行起来再调整。','用自己真实的设备或模拟器试用，记录哪里不能用。','根据反馈迭代，做好隐私、测试、发布准备。'],'验收：能运行，能完成一个明确操作，知道下一步怎么改善。'),
 'one-person-company-ip':('把 AI 用到日常工作','AI 的价值不是看起来会做很多事，而是帮你完成一件真正有用的小事。',['用手机把收藏、会议要点等资料整理成可复用内容。','借助 WorkBuddy 等智能体执行一个具体任务。','涉及手机远程控制电脑时，以实际账号支持为准；同账号、设备在线与授权是前提。','最后实际打开结果核验，能用才算完成。'],'验收：一个可检查的结果，不把还没实测的能力说成已经跑通。'),
 'focuslock-case':('FocusLock 产品实践','一款帮自己减少干扰、留出专注时间的独立 App。',['从经常被手机打断的真实问题出发。','选择想屏蔽的 App 或网站，安排一段专注时间。','实际用一段时间，看看是否能减少干扰。','持续根据真实使用和用户反馈迭代。'],'验收：打开产品，设置并开始一次专注。可从 App Store 了解当前版本。')}
for slug,(title,desc,steps,accept) in details.items():
 content=intro('Small steps',f'{title}',esc(desc))+band('怎么做','A practical path','<ol class="list">'+''.join(f'<li><strong>{i+1:02d}</strong><span>{esc(x)}</span></li>' for i,x in enumerate(steps))+'</ol><p class="note">'+esc(accept)+'</p>','mint')+'<section class="wrap band">'+button('/courses/','返回 AI 实操',True)+(' '+button(APPS[0][4],'打开 FocusLock') if slug=='focuslock-case' else '')+'</section>'
 write('/courses/'+slug+'/',title,desc,content)
write('/works/','我的 App 作品','阳明九哈科技已经推出的九款应用，按实际产品展示。',intro('My Apps','9 款 App，<br><em>从真实需求出发。</em>','专注、记录、清理、创作和效率。每个产品都是从一件具体问题开始。')+band('全部作品','Explore',appcards(APPS),'mint'))
write('/media/','自媒体｜AI 实操与成长','阳明老伙计与阳明知行路，两个独立内容方向。',intro('My channels','分享 AI 实操，<br><em>也记录真实成长。</em>','我在抖音和视频号记录自己的实践。面对 AI 小白，先分享能做成的小事；面对自己，练表达、读书、复盘、行动。')+band('两个账号','Two journeys',cards([('阳明老伙计','陪 AI 小白用 AI 做成一件马上能用的小事。近期分享手机知识库、AI 智能体、手机工作台及 App 实操。','AI 实操','/courses/','mint'),('阳明知行路','记录从零开始的改变，读点书、聊聊感悟、把学过的知识用出来。','成长记录','/story/','blush')],True),'paper')+band('为什么这样做内容','Real feedback','<div class="split"><p>一开始分享 AI 开发 App，后来发现不少人没有电脑，反而更需要手机就能做的事。方向不是一开始想出来的，是边做边从真实反馈中调整出来的。</p><div class="card"><h3>先解决一个问题</h3><p>实拍、实测、真实结果。让观众能跟着操作，尽快得到正反馈。</p></div></div>','mint'))
write('/story/','关于我｜阳明知行路','张晓檬，科技公司创始人、独立开发者与AI实操记录者。',intro('About Yangming','把学到的东西，<br><em>用到生活里。</em>','我是张晓檬，阳明九哈科技创始人，曾就职于百度，有 10 年以上 iOS 开发经验。如今从软件开发者走向一人公司创业，已经推出 9 款 App。')+band('现在做的事','In practice',cards([('AI 与独立开发','用 AI 把想法做成可以实际使用的产品，持续做真实需求验证。','产品','/works/','mint'),('AI 企业赋能','探索 AI 应用如何解决企业工作中的实际问题。','企业方向','https://yangmingjiuha.xyz/','sky'),('自媒体与成长','一个月从零增长到 1800 多名抖音粉丝。新账号记录自己的改变，分享实际经验。','内容','/media/','blush')]),'paper')+band('知行合一','Learn and act','<div class="split"><p>王阳明讲的知行合一有一点让我特别有感触：别老想着别人怎么看自己，先把想做的事情做起来。在做的过程中发现问题，再解决问题。</p><div class="card"><h3>走着走着，方向就清楚了。</h3><p>读书、思考、行动，记录真实日常。把对自己有用的东西分享出来，希望对别人也有用。</p></div></div>','mint'))
write('/plan/','我的 AI 实践方法','从真实问题出发，在实践中验证，再沉淀可复用的知识。',intro('My workflow','学到的东西，<br><em>要真正用出来。</em>','一次实践，不只是解决眼前的问题，还可以变成下次用得上的知识。')+band('五个动作','Practice loop','<ol class="list">'+''.join(f'<li><strong>{i+1:02d}</strong><span>{x}</span></li>' for i,x in enumerate(['发现一个真实问题，先把结果说清楚。','让 AI 帮忙做一个小任务，不一开始追求完美。','实际打开结果检查，没跑通就如实记录。','把过程和经验整理进自己的知识库。','下一次用到它，再补充和迭代，分享真正有用的经验。']))+'</ol><div class="buttons">'+button('/workbench/','试用轻量任务卡')+'</div>','mint'))
write('/workbench/','轻量 AI 任务卡','用一张任务卡把真实问题、执行动作和验收标准说清楚。',intro('A small workbench','先写清问题，<br><em>再让 AI 帮你做事。</em>','一个不需要登录的小工具。任务只保存在你当前浏览器，不调用 AI 接口，不连接私人知识库。')+band('创建一张任务卡','Local first','<div class="grid two"><div class="card"><form id="task-form" class="form"><label>想解决的问题<input id="goal" maxlength="200" required placeholder="例如：把今天的会议笔记整理成待办"></label><label>要 AI 做什么<textarea id="action" maxlength="1200" required placeholder="说清范围和具体步骤"></textarea></label><label>完成标准<textarea id="check" maxlength="1200" required placeholder="例如：得到一张能勾选的待办表"></textarea></label><button class="primary" type="submit">生成任务卡</button></form><p id="status" class="status" role="status"></p></div><div class="card workbench-card"><h3>你的任务简报</h3><pre id="output" class="task-output">填写三个字段，生成任务简报。</pre><button id="copy" type="button">复制任务简报</button></div></div><div id="task-list"></div><script defer src="/assets/workbench.js"></script>','mint'))
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n')
routes=['/','/courses/']+['/courses/'+x+'/' for x in details]+['/works/','/media/','/story/','/plan/','/workbench/']
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+x+'</loc></url>' for x in routes)+'</urlset>')
# A standalone 404 page with no private references.
(root/'404.html').write_text('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>找不到页面｜阳明老伙计</title><link rel="stylesheet" href="/assets/site.css"></head><body>'+nav()+'<main class="wrap intro"><h1>这个页面走丢了。</h1><p>你可以回到首页，继续看 AI 实操和 App 作品。</p>'+button('/','返回首页',True)+'</main>'+footer()+'</body></html>')
