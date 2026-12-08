/* YKL Mac Fix — v2 design system (matched to the client reference mockup) */

:root{
  --blue:#0171FD;
  --blue-dark:#0159C9;
  --blue-soft:#E8F1FF;
  --green:#01BA47;
  --green-dark:#019B3B;
  --bar:#1B2028;
  --ink:#101828;
  --ink-70:#475467;
  --ink-50:#667085;
  --line:#E4E9F0;
  --ink-20:#C3CBD6;   /* unlit state of the scrubbed statement; a tint of --ink, not a new hue */
  --band:#F5F7F9;
  --band-2:#F2F7FA;
  --dark:#030505;
  --r:14px;
  --e:cubic-bezier(.22,1,.36,1);
  --maxw:1240px;
}

*{margin:0;padding:0;box-sizing:border-box}
html{scrollbar-width:thin;overflow-x:clip;-webkit-text-size-adjust:100%}
html.lenis,html.lenis body{height:auto}
.lenis.lenis-smooth{scroll-behavior:auto!important}
body{
  font-family:"Inter","Helvetica Neue",Arial,sans-serif;
  color:var(--ink);background:#fff;
  font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased;
}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
ul{list-style:none}
button{font:inherit;border:0;background:none;cursor:pointer;color:inherit}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 24px}
.script{font-family:"Caveat",cursive;font-weight:600}

h1,h2,h3,h4{line-height:1.15;letter-spacing:-.022em;font-weight:700}
.h1{font-size:clamp(34px,4.6vw,56px);font-weight:800;letter-spacing:-.03em;line-height:1.08}
.h2{font-size:clamp(26px,3.1vw,38px);font-weight:800;letter-spacing:-.028em}
.h3{font-size:clamp(17px,1.5vw,19px);font-weight:700}
.lead{font-size:clamp(16px,1.35vw,18px);color:var(--ink-70)}

/* ---------- buttons ---------- */
.btn{
  display:inline-flex;align-items:center;justify-content:center;gap:9px;
  padding:13px 22px;border-radius:9px;font-weight:600;font-size:15px;
  background:var(--blue);color:#fff;white-space:nowrap;
  transition:background .25s var(--e),transform .25s var(--e),box-shadow .25s var(--e);
}
.btn:hover{background:var(--blue-dark);transform:translateY(-2px);box-shadow:0 10px 24px rgba(1,113,253,.28)}
.btn svg{width:17px;height:17px;flex:none}
.btn--wa{background:var(--green)}
.btn--wa:hover{background:var(--green-dark);box-shadow:0 10px 24px rgba(1,186,71,.3)}
.btn--ghost{background:transparent;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.38)}
.btn--ghost:hover{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1px #fff}
.btn--line{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--line)}
.btn--line:hover{background:var(--ink);color:#fff;box-shadow:inset 0 0 0 1px var(--ink)}
.arrow-link{
  display:inline-flex;align-items:center;gap:7px;color:var(--blue);
  font-weight:600;font-size:14.5px;transition:gap .25s var(--e),color .2s;
}
.arrow-link svg{width:15px;height:15px;stroke:currentColor;fill:none;stroke-width:2}
.arrow-link:hover{gap:12px;color:var(--blue-dark)}

/* ---------- utility bar ---------- */
.ubar{background:var(--bar);color:rgba(255,255,255,.82);font-size:12.5px}
.ubar .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:38px}
.ubar-usp{display:flex;align-items:center;gap:0;flex-wrap:wrap}
.ubar-usp span{padding:0 14px;position:relative;white-space:nowrap}
.ubar-usp span+span::before{content:"";position:absolute;left:0;top:50%;height:12px;width:1px;background:rgba(255,255,255,.22);transform:translateY(-50%)}
.ubar-act{display:flex;align-items:center;gap:20px;flex:none}
.ubar-act a{display:inline-flex;align-items:center;gap:7px;transition:color .2s}
.ubar-act a:hover{color:#fff}
.ubar-act svg{width:14px;height:14px;flex:none}
.ubar-act .wa svg{fill:var(--green)}

/* ---------- header ---------- */
.hdr{position:sticky;top:0;z-index:90;background:#fff;border-bottom:1px solid var(--line);transition:box-shadow .3s,padding .3s}
.hdr.stuck{box-shadow:0 6px 24px rgba(16,24,40,.07)}
.hdr .wrap{display:flex;align-items:center;gap:30px;min-height:74px;transition:min-height .3s var(--e)}
.hdr.stuck .wrap{min-height:64px}
.brand{display:flex;flex-direction:column;flex:none;line-height:1}
.brand-row{display:flex;align-items:center;gap:9px}
.brand-row img{height:25px;width:auto}
.brand-row b{font-size:19px;font-weight:800;letter-spacing:-.02em}
.brand small{font-size:9.5px;color:var(--ink-50);letter-spacing:.01em;margin-top:5px;font-weight:500}
.nav{display:flex;align-items:center;gap:26px;margin-left:auto}
.nav>li{position:relative}
.nav>li>a{
  display:inline-flex;align-items:center;gap:5px;font-size:14.5px;font-weight:500;
  color:var(--ink-70);padding:26px 0;transition:color .2s;
}
.nav>li>a:hover,.nav>li.on>a{color:var(--blue)}
.nav>li>a svg{width:11px;height:11px;stroke:currentColor;fill:none;stroke-width:2.4;transition:transform .25s var(--e)}
.nav>li:hover>a svg{transform:rotate(180deg)}
.drop{
  position:absolute;top:100%;left:-18px;min-width:246px;background:#fff;
  border:1px solid var(--line);border-radius:12px;box-shadow:0 18px 44px rgba(16,24,40,.13);
  padding:8px;opacity:0;visibility:hidden;transform:translateY(8px);
  transition:opacity .24s var(--e),transform .24s var(--e),visibility .24s;
}
.nav>li:hover .drop,.nav>li:focus-within .drop{opacity:1;visibility:visible;transform:none}
.drop a{display:block;padding:10px 13px;border-radius:8px;font-size:14px;color:var(--ink-70);transition:background .18s,color .18s}
.drop a:hover{background:var(--blue-soft);color:var(--blue)}
.hdr .btn{flex:none}
.burger{display:none;flex-direction:column;gap:5px;padding:9px;margin-left:auto}
.burger span{width:22px;height:2px;background:var(--ink);border-radius:2px;transition:transform .3s var(--e),opacity .25s}
.burger.open span:nth-child(1){transform:translateY(7px) rotate(45deg)}
.burger.open span:nth-child(2){opacity:0}
.burger.open span:nth-child(3){transform:translateY(-7px) rotate(-45deg)}

/* mobile drawer */
.drawer{
  position:fixed;inset:0;z-index:95;background:#fff;padding:90px 26px 40px;overflow-y:auto;
  opacity:0;visibility:hidden;transform:translateY(-10px);
  transition:opacity .3s var(--e),transform .3s var(--e),visibility .3s;
}
.drawer.open{opacity:1;visibility:visible;transform:none}
.drawer h4{font-size:14px;color:var(--ink-50);margin:26px 0 8px;font-weight:600}
.drawer a{display:block;padding:11px 0;font-size:17px;font-weight:600;border-bottom:1px solid var(--line)}
.drawer .btn{margin-top:26px;width:100%}
body.locked{overflow:hidden}

/* ---------- hero ---------- */
.hero{position:relative;background:var(--dark);color:#fff;overflow:hidden}
.hero::after{content:"";position:absolute;inset:0;background:radial-gradient(90% 70% at 78% 45%,rgba(1,113,253,.16),transparent 70%);pointer-events:none}
.hero .wrap{position:relative;z-index:2;display:grid;grid-template-columns:1.06fr .94fr;gap:40px;align-items:center;min-height:clamp(460px,52vw,560px);padding-block:clamp(46px,5vw,64px)}
.hero h1{color:#fff;max-width:14ch}
.hero-sub{font-size:clamp(16px,1.6vw,20px);color:rgba(255,255,255,.9);font-weight:500;margin-top:16px}
.hero-usp{display:flex;flex-wrap:wrap;gap:0;margin-top:18px;font-size:13.5px;color:rgba(255,255,255,.72)}
.hero-usp span{padding-right:14px;margin-right:14px;position:relative}
.hero-usp span:not(:last-child)::after{content:"";position:absolute;right:0;top:50%;width:1px;height:12px;background:rgba(255,255,255,.26);transform:translateY(-50%)}
.hero-models{margin-top:16px;font-size:14px;color:rgba(255,255,255,.62);line-height:1.9}
.hero-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.hero-art{position:relative}
.hero-art img{width:100%;height:auto;mix-blend-mode:screen;
  -webkit-mask-image:radial-gradient(74% 70% at 52% 48%,#000 52%,rgba(0,0,0,.6) 78%,transparent 100%);
  mask-image:radial-gradient(74% 70% at 52% 48%,#000 52%,rgba(0,0,0,.6) 78%,transparent 100%)}
.hero-script{
  position:absolute;right:2%;top:2%;z-index:3;text-align:right;
  font-size:clamp(20px,2.3vw,30px);color:#fff;line-height:1.28;transform:rotate(-5deg);
}
.hero-script u{display:block;height:3px;width:120px;background:var(--blue);border-radius:3px;margin:8px 0 0 auto;
  transform:scaleX(0);transform-origin:right;transition:transform .8s .5s var(--e)}
.hero-script.in u{transform:scaleX(1)}

/* ---------- trust bar ---------- */
.trust{background:#fff;border-bottom:1px solid var(--line)}
.trust .wrap{display:grid;grid-template-columns:repeat(6,1fr);gap:0}
.trust-i{padding:26px 16px;text-align:center;position:relative}
.trust-i+.trust-i::before{content:"";position:absolute;left:0;top:26px;bottom:26px;width:1px;background:var(--line)}
.trust-i svg{width:26px;height:26px;margin:0 auto 10px;stroke:var(--blue);fill:none;stroke-width:1.7}
.trust-i b{display:block;font-size:14.5px;font-weight:700}
.trust-i small{display:block;font-size:12.5px;color:var(--ink-50);margin-top:3px}

/* ---------- sections ---------- */
.sec{padding:clamp(52px,6.4vw,84px) 0}
.sec--band{background:var(--band)}
.sec--band2{background:var(--band-2)}
.sec-head{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-bottom:clamp(26px,3vw,38px)}

/* service cards */
.svc-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:18px}
.svc{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;
  transition:transform .35s var(--e),box-shadow .35s var(--e),border-color .3s}
.svc:hover{transform:translateY(-6px);box-shadow:0 18px 38px rgba(16,24,40,.12);border-color:#D7E2F2}
.svc-img{aspect-ratio:4/3;overflow:hidden;background:#0B0B0C}
.svc-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}
.svc:hover .svc-img img{transform:scale(1.07)}
.svc-b{padding:15px 15px 17px;display:flex;flex-direction:column;gap:6px;flex:1}
.svc-b h3{font-size:15.5px;font-weight:700}
.svc-b p{font-size:13px;color:var(--ink-50);line-height:1.5;flex:1}

/* devices row */
.dev-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:0}
.dev{padding:20px 12px 18px;text-align:center;position:relative;transition:transform .35s var(--e)}
.dev+.dev::before{content:"";position:absolute;left:0;top:24px;bottom:24px;width:1px;background:var(--line)}
.dev:hover{transform:translateY(-6px)}
.dev-ph{height:clamp(96px,10vw,128px);display:flex;align-items:flex-end;justify-content:center;margin-bottom:12px}
.dev-ph img{max-height:100%;width:auto;object-fit:contain}
.dev b{font-size:14px;font-weight:600;transition:color .2s}
.dev:hover b{color:var(--blue)}
.tag{
  position:absolute;top:8px;left:50%;transform:translateX(26px);
  background:var(--blue);color:#fff;font-size:10.5px;font-weight:700;
  padding:3px 9px;border-radius:5px;letter-spacing:.02em;
}

/* locations + why */
.loc-why{display:grid;grid-template-columns:1.02fr .98fr;gap:clamp(26px,3.4vw,46px);align-items:start}
.loc-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.loc{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;
  transition:transform .35s var(--e),box-shadow .35s var(--e)}
.loc:hover{transform:translateY(-5px);box-shadow:0 16px 34px rgba(16,24,40,.11)}
.loc-img{aspect-ratio:16/10;overflow:hidden}
.loc-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}
.loc:hover .loc-img img{transform:scale(1.06)}
.loc-b{padding:15px 16px 17px}
.loc-b h3{font-size:16px;margin-bottom:8px}
.loc-b address{font-style:normal;font-size:13.5px;color:var(--ink-50);line-height:1.55}
.loc-row{display:flex;align-items:flex-start;gap:8px;margin-top:9px;font-size:13.5px;color:var(--ink-70)}
.loc-row svg{width:15px;height:15px;stroke:var(--blue);fill:none;stroke-width:1.8;flex:none;margin-top:2px}
.why{position:relative}
.why-list{display:flex;flex-direction:column;gap:17px;margin-top:18px}
.why-i{display:flex;gap:13px}
.why-i svg{width:30px;height:30px;flex:none;stroke:var(--blue);fill:none;stroke-width:1.6}
.why-i b{display:block;font-size:14.5px;font-weight:700}
.why-i span{display:block;font-size:13.5px;color:var(--ink-50);line-height:1.5;margin-top:2px}
.why-art{position:relative;margin-top:24px;border-radius:var(--r);overflow:hidden;background:var(--band);padding:22px}
.why-art img{width:74%;margin-left:auto}
.why-script{position:absolute;left:22px;top:26px;font-size:clamp(17px,1.9vw,25px);line-height:1.3;color:var(--ink);transform:rotate(-3deg)}

/* process */
.proc{display:grid;grid-template-columns:repeat(5,1fr);gap:0;position:relative}
.proc-i{text-align:center;padding:0 14px;position:relative}
.proc-ic{
  width:56px;height:56px;border-radius:50%;background:var(--blue-soft);
  display:flex;align-items:center;justify-content:center;margin:0 auto 14px;
  transition:transform .4s var(--e),background .3s;
}
.proc-i:hover .proc-ic{transform:translateY(-5px) scale(1.06);background:#D6E8FF}
.proc-ic svg{width:25px;height:25px;stroke:var(--blue);fill:none;stroke-width:1.7}
.proc-i b{display:block;font-size:15px;font-weight:700}
.proc-i p{font-size:13px;color:var(--ink-50);line-height:1.5;margin-top:5px}
.proc-i:not(:last-child)::after{
  content:"";position:absolute;top:28px;right:-11px;width:22px;height:2px;background:var(--line);
  transform:scaleX(0);transform-origin:left;transition:transform .5s var(--e);
}
.proc.in .proc-i:not(:last-child)::after{transform:scaleX(1)}
.proc.in .proc-i:nth-child(2)::after{transition-delay:.12s}
.proc.in .proc-i:nth-child(3)::after{transition-delay:.24s}
.proc.in .proc-i:nth-child(4)::after{transition-delay:.36s}

/* stats strip */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:0;background:var(--bar);border-radius:var(--r);overflow:hidden}
.stat{padding:30px 18px;text-align:center;color:#fff;position:relative}
.stat+.stat::before{content:"";position:absolute;left:0;top:28px;bottom:28px;width:1px;background:rgba(255,255,255,.14)}
.stat .n{font-size:clamp(28px,3.2vw,40px);font-weight:800;letter-spacing:-.03em}
.stat small{display:block;font-size:13px;color:rgba(255,255,255,.66);margin-top:4px}

/* reviews */
.rev-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.rev{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px;display:flex;flex-direction:column;gap:11px;
  transition:transform .35s var(--e),box-shadow .35s var(--e)}
.rev:hover{transform:translateY(-5px);box-shadow:0 16px 34px rgba(16,24,40,.1)}
.stars{display:flex;gap:2px}
.stars svg{width:15px;height:15px;fill:#FFB020}
.rev p{font-size:14px;color:var(--ink-70);line-height:1.6;flex:1}
.rev-who{display:flex;align-items:center;gap:10px;font-size:13.5px;font-weight:600}
.rev-who i{width:32px;height:32px;border-radius:50%;background:var(--blue-soft);color:var(--blue);
  display:flex;align-items:center;justify-content:center;font-style:normal;font-size:12.5px;font-weight:700}

/* faq */
.faq{max-width:880px;margin:0 auto}
.faq-i{border-bottom:1px solid var(--line)}
.faq-q{width:100%;display:flex;align-items:center;justify-content:space-between;gap:16px;text-align:left;
  padding:19px 0;font-size:16px;font-weight:600}
.faq-q svg{width:18px;height:18px;stroke:var(--blue);fill:none;stroke-width:2;flex:none;transition:transform .3s var(--e)}
.faq-i.open .faq-q svg{transform:rotate(45deg)}
.faq-a{overflow:hidden;height:0;transition:height .35s var(--e)}
.faq-a p{padding:0 0 19px;font-size:14.5px;color:var(--ink-70);line-height:1.65;max-width:76ch}

/* cta band */
.cta{background:var(--bar);color:#fff;border-radius:var(--r);padding:clamp(30px,3.6vw,46px);
  display:flex;align-items:center;justify-content:space-between;gap:26px;flex-wrap:wrap;position:relative;overflow:hidden}
.cta::before{content:"";position:absolute;inset:0;background:radial-gradient(70% 120% at 82% 50%,rgba(1,113,253,.30),transparent 68%)}
.cta>*{position:relative;z-index:1}
.cta h2{color:#fff;max-width:18ch}
.cta p{color:rgba(255,255,255,.7);margin-top:9px;font-size:15px;max-width:46ch}
.cta-btns{display:flex;gap:12px;flex-wrap:wrap}

/* footer */
.ft{background:#0B0F16;color:rgba(255,255,255,.62);padding:clamp(44px,5vw,64px) 0 28px;font-size:14px}
.ft-top{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.3fr;gap:32px}
.ft h5{color:#fff;font-size:14px;margin-bottom:16px;font-weight:600}
.ft ul{display:flex;flex-direction:column;gap:9px}
.ft a{transition:color .2s}
.ft a:hover{color:#fff}
.ft-brand img{height:26px;margin-bottom:12px}
.ft-brand p{max-width:34ch;line-height:1.6}
.ft-soc{display:flex;gap:10px;margin-top:16px}
.ft-soc a{width:34px;height:34px;border-radius:8px;background:rgba(255,255,255,.07);display:flex;align-items:center;justify-content:center;transition:background .25s,transform .25s var(--e)}
.ft-soc a:hover{background:var(--blue);transform:translateY(-2px)}
.ft-soc svg{width:15px;height:15px;fill:currentColor}
.ft-base{margin-top:34px;padding-top:20px;border-top:1px solid rgba(255,255,255,.1);
  display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;font-size:13px}

/* floating whatsapp */
.fab{position:fixed;right:22px;bottom:22px;z-index:80;width:54px;height:54px;border-radius:50%;
  background:var(--green);display:flex;align-items:center;justify-content:center;
  box-shadow:0 10px 26px rgba(1,186,71,.36);transition:transform .3s var(--e)}
.fab:hover{transform:translateY(-4px) scale(1.05)}
.fab svg{width:27px;height:27px;fill:#fff}

/* ---------- motion ---------- */
.rv{opacity:0;transform:translateY(26px);transition:opacity .75s var(--e),transform .75s var(--e);transition-delay:var(--d,0s)}
.rv.in{opacity:1;transform:none}
.mask{display:block;overflow:hidden}
.mask>*{display:block;transform:translateY(105%);transition:transform .9s var(--e);transition-delay:var(--d,0s)}
.mask.in>*{transform:none}
.zoom{overflow:hidden}
.zoom img{transform:scale(1.14);transition:transform 1.3s var(--e)}
.zoom.in img{transform:scale(1)}
@media (prefers-reduced-motion:reduce){
  .rv,.mask>*,.zoom img,.hero-script u,.proc-i::after{opacity:1!important;transform:none!important;transition:none!important}
}

/* ---------- responsive ---------- */
@media (max-width:1100px){
  .svc-grid{grid-template-columns:repeat(3,1fr)}
  .dev-grid{grid-template-columns:repeat(3,1fr)}
  .dev:nth-child(4)::before{display:none}
  .trust .wrap{grid-template-columns:repeat(3,1fr)}
  .trust-i:nth-child(4)::before{display:none}
  .loc-why{grid-template-columns:1fr}
  .proc{grid-template-columns:repeat(5,1fr);gap:0}
  .ft-top{grid-template-columns:1fr 1fr}
}
@media (max-width:980px){
  .nav,.hdr>.wrap>.btn{display:none}
  .burger{display:flex}
  .hero .wrap{grid-template-columns:1fr;text-align:left}
  .hero-art{order:-1;max-width:520px}
  .hero-script{position:static;text-align:left;transform:none;margin-bottom:10px}
  .hero-script u{margin-left:0}
}
@media (max-width:760px){
  .svc-grid{grid-template-columns:repeat(2,1fr)}
  .rev-grid{grid-template-columns:1fr}
  .loc-grid{grid-template-columns:1fr}
  .proc{grid-template-columns:1fr 1fr;gap:26px 0}
  .proc-i::after{display:none!important}
  .stats{grid-template-columns:1fr 1fr}
  .stat:nth-child(3)::before{display:none}
  .ubar-usp{display:none}
  .ubar .wrap{justify-content:center}
}
@media (max-width:560px){
  .trust .wrap{grid-template-columns:1fr 1fr}
  .trust-i:nth-child(odd)::before{display:none}
  .trust-i:nth-child(even)::before{display:block}
  .dev-grid{grid-template-columns:1fr 1fr}
  .dev:nth-child(odd)::before{display:none}
  .ft-top{grid-template-columns:1fr}
  .cta{flex-direction:column;align-items:flex-start}
}

/* scroll progress */
.sprog{position:fixed;top:0;left:0;height:3px;width:100%;transform:scaleX(0);transform-origin:left;
  background:linear-gradient(90deg,var(--blue),#4FA0FF);z-index:100;pointer-events:none}

/* ================= INNER PAGES ================= */

/* page hero */
.phero{background:var(--dark);color:#fff;position:relative;overflow:hidden;padding:clamp(48px,5.4vw,74px) 0 clamp(52px,5.8vw,78px)}
.phero::after{content:"";position:absolute;inset:0;background:radial-gradient(80% 90% at 84% 40%,rgba(1,113,253,.18),transparent 70%);pointer-events:none}
.phero .wrap{position:relative;z-index:2;display:grid;grid-template-columns:1.15fr .85fr;gap:38px;align-items:center}
.phero.phero--plain .wrap{grid-template-columns:1fr;max-width:840px}
.crumb{font-size:13px;color:rgba(255,255,255,.55);margin-bottom:14px}
.crumb a{transition:color .2s}
.crumb a:hover{color:#fff}
.crumb span{padding:0 7px;opacity:.5}
.phero h1{color:#fff;font-size:clamp(30px,3.9vw,46px);font-weight:800;letter-spacing:-.03em;max-width:17ch}
.phero p.lead{color:rgba(255,255,255,.76);margin-top:14px;max-width:56ch}
.phero .hero-cta{margin-top:24px}
.phero-art{position:relative;padding-top:38px}
.phero-art img{width:100%;border-radius:var(--r)}
.phero-script{position:absolute;right:6px;top:-10px;font-size:clamp(18px,2vw,26px);line-height:1.25;color:#fff;transform:rotate(-4deg);z-index:3;text-align:right}

/* rich content + aside */
.rich{display:grid;grid-template-columns:1fr 340px;gap:clamp(28px,3.6vw,52px);align-items:start}
.prose h2{font-size:clamp(23px,2.4vw,30px);margin:34px 0 12px}
.prose h2:first-child{margin-top:0}
.prose h3{font-size:18px;margin:24px 0 8px}
.prose p{color:var(--ink-70);margin-bottom:14px;max-width:72ch}
ul.ticks{display:flex;flex-direction:column;gap:10px;margin:4px 0 18px}
ul.ticks li{display:flex;gap:10px;font-size:15px;color:var(--ink-70)}
ul.ticks li::before{content:"";flex:none;width:19px;height:19px;margin-top:2px;border-radius:50%;
  background:var(--blue-soft) url("data:image/svg+xml;charset=utf-8,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%230171FD' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12l5 5L20 7'/%3E%3C/svg%3E") center/11px no-repeat}
.prose img{border-radius:var(--r);margin:18px 0}
.aside{position:sticky;top:96px;display:flex;flex-direction:column;gap:16px}
.abox{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:20px}
.abox--dark{background:var(--bar);color:#fff;border-color:transparent}
.abox--dark p{color:rgba(255,255,255,.7)}
.abox h4{font-size:16px;margin-bottom:10px}
.abox p{font-size:13.5px;color:var(--ink-50);line-height:1.6;margin-bottom:14px}
.abox .btn{width:100%}
.abox ul{display:flex;flex-direction:column;gap:9px;font-size:13.5px;color:var(--ink-70)}
.abox ul li{display:flex;gap:8px}
.abox ul li b{color:var(--ink);font-weight:600}

/* symptom chips */
.sym{display:flex;flex-wrap:wrap;gap:9px;margin:4px 0 20px}
.sym span{background:#fff;border:1px solid var(--line);border-radius:100px;padding:8px 15px;font-size:13.5px;color:var(--ink-70);
  transition:border-color .25s,color .25s,transform .25s var(--e)}
.sym span:hover{border-color:var(--blue);color:var(--blue);transform:translateY(-2px)}

/* generic media tiles */
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tiles--2{grid-template-columns:repeat(2,1fr)}
.tiles--4{grid-template-columns:repeat(4,1fr)}
.tile{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;
  transition:transform .35s var(--e),box-shadow .35s var(--e)}
.tile:hover{transform:translateY(-6px);box-shadow:0 18px 38px rgba(16,24,40,.12)}
.tile-img{aspect-ratio:3/2;overflow:hidden;background:var(--band)}
.tile-img img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}
.tile:hover .tile-img img{transform:scale(1.06)}
.tile-img--contain{display:flex;align-items:center;justify-content:center;padding:20px}
.tile-img--contain img{width:auto;height:100%;object-fit:contain}
.tile-b{padding:17px 18px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.tile-b h3{font-size:17px}
.tile-b p{font-size:13.5px;color:var(--ink-50);line-height:1.55;flex:1}

/* team */
.team-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.team-card{border-radius:var(--r);overflow:hidden;background:#fff;border:1px solid var(--line);
  transition:transform .35s var(--e),box-shadow .35s var(--e)}
.team-card:hover{transform:translateY(-6px);box-shadow:0 18px 38px rgba(16,24,40,.12)}
.team-card .ph{aspect-ratio:4/5;overflow:hidden}
.team-card img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}
.team-card:hover img{transform:scale(1.05)}
.team-card b{display:block;padding:14px 16px 4px;font-size:15px}
.team-card small{display:block;padding:0 16px 16px;font-size:12.5px;color:var(--ink-50)}

/* blog */
.post-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.post{background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;
  transition:transform .35s var(--e),box-shadow .35s var(--e)}
.post:hover{transform:translateY(-6px);box-shadow:0 18px 38px rgba(16,24,40,.12)}
.post .ph{aspect-ratio:16/10;overflow:hidden}
.post .ph img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--e)}
.post:hover .ph img{transform:scale(1.06)}
.post-b{padding:18px 18px 22px;display:flex;flex-direction:column;gap:9px;flex:1}
.post-b .meta{font-size:12px;color:var(--ink-50);letter-spacing:.01em}
.post-b h3{font-size:18px;line-height:1.3}
.post-b p{font-size:13.5px;color:var(--ink-50);line-height:1.55;flex:1}

/* form */
.form{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:clamp(22px,2.6vw,30px)}
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.f{display:flex;flex-direction:column;gap:6px}
.f--full{grid-column:1/-1}
.f label{font-size:13px;font-weight:600}
.f input,.f select,.f textarea{
  font:inherit;font-size:14.5px;padding:11px 13px;border:1px solid var(--line);border-radius:9px;background:#fff;color:var(--ink);
  transition:border-color .2s,box-shadow .2s}
.f textarea{min-height:120px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--blue);box-shadow:0 0 0 3px rgba(1,113,253,.14)}
.form .btn{margin-top:16px}
.fnote{font-size:12.5px;color:var(--ink-50);margin-top:12px}
.fdone{display:none;background:var(--blue-soft);color:var(--blue-dark);border-radius:9px;padding:13px 15px;font-size:14px;font-weight:600;margin-top:14px}
.fdone.on{display:block}

/* map */
.map{border-radius:var(--r);overflow:hidden;border:1px solid var(--line);background:var(--band);aspect-ratio:16/9}
.map iframe{width:100%;height:100%;border:0;display:block}

/* split feature row */
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(26px,3.4vw,50px);align-items:center}
.split--flip .split-media{order:2}
.split-media img{width:100%;border-radius:var(--r)}
.split-copy h2{margin-bottom:12px}
.split-copy p{color:var(--ink-70);margin-bottom:14px;max-width:52ch}

@media (max-width:1100px){
  .rich{grid-template-columns:1fr}
  .aside{position:static;flex-direction:row;flex-wrap:wrap}
  .aside>*{flex:1 1 280px}
  .tiles--4{grid-template-columns:repeat(2,1fr)}
  .team-grid{grid-template-columns:repeat(3,1fr)}
  .post-grid{grid-template-columns:repeat(2,1fr)}
}
@media (max-width:980px){
  .phero .wrap{grid-template-columns:1fr}
  .phero-art{max-width:560px;padding-top:0}
  .phero-script{position:static;text-align:left;transform:none;margin-bottom:8px}
  .split{grid-template-columns:1fr}
  .split--flip .split-media{order:0}
}
@media (max-width:760px){
  .tiles,.tiles--2,.tiles--4{grid-template-columns:1fr 1fr}
  .team-grid{grid-template-columns:1fr 1fr}
  .post-grid{grid-template-columns:1fr}
  .fgrid{grid-template-columns:1fr}
}
@media (max-width:560px){
  .tiles,.tiles--2,.tiles--4{grid-template-columns:1fr}
}

/* ============================================================================
   CRAFT LAYER
   Same palette, same typefaces, same section order. This layer exists to take
   the generated-template feel out of the build: real type-scale contrast,
   hairline rules instead of wall-to-wall bordered cards, asymmetry, and motion
   that is authored per section rather than one fade sprayed over everything.
   Loaded last, so it overrides the base rules above at equal specificity.
   ========================================================================== */

/* ---- 1. type scale with actual contrast ---- */
.h1{font-size:clamp(36px,5vw,62px);letter-spacing:-.035em;line-height:1.03}
.h2{font-size:clamp(29px,3.9vw,47px);letter-spacing:-.034em;line-height:1.06}
.h3{font-size:clamp(17px,1.45vw,18.5px);letter-spacing:-.012em}
.lead{font-size:clamp(16px,1.25vw,17.5px);line-height:1.58;color:var(--ink-70)}
.acc{color:var(--blue)}

/* ---- 2. section headers: a hairline instead of a decorative accent ---- */
.sec-head{
  align-items:flex-end;gap:28px;
  padding-bottom:20px;border-bottom:1px solid var(--line);
  margin-bottom:clamp(26px,3vw,40px);
}
.sec-head h2,.sec-head .h2{max-width:20ch}
.sec-head .lead{margin-top:12px}
.sec-head .arrow-link{padding-bottom:4px}
.sec-head--center{justify-content:center;text-align:center;border-bottom:0;padding-bottom:0}
.sec-head--center h2,.sec-head--center .h2{max-width:none}
.sec-head--center .lead{margin-left:auto;margin-right:auto}
/* the handwritten accent is now a rarity, not the opener of every section */
.sec-head .script{display:none}
.sec-head--keepscript .script{display:block;margin-bottom:2px}
.sec-count{font-size:clamp(20px,2.4vw,30px);font-weight:500;color:var(--ink-50);letter-spacing:-.02em;white-space:nowrap}

/* ---- 3. scroll-scrubbed statement ---- */
.say{
  font-size:clamp(20px,2.5vw,31px);font-weight:600;letter-spacing:-.025em;line-height:1.35;
  max-width:24ch;color:var(--ink);
}
.say--wide{max-width:34ch}
.say w{color:var(--ink-20);transition:color .34s ease}
.say w.lit{color:var(--ink)}
.say w.blue.lit{color:var(--blue)}
@media (prefers-reduced-motion:reduce){.say w{color:var(--ink)}.say w.blue{color:var(--blue)}}

/* ---- 4. hairline row lists (replaces several boxed grids) ---- */
.rows{border-top:1px solid var(--line)}
.rows-i{
  display:grid;grid-template-columns:minmax(120px,.34fr) 1fr;gap:20px;align-items:baseline;
  padding:clamp(17px,1.9vw,24px) 0;border-bottom:1px solid var(--line);
  transition:padding-left .4s var(--e);
}
.rows-i:hover{padding-left:8px}
.rows-n{font-size:clamp(30px,3.6vw,46px);font-weight:700;letter-spacing:-.04em;line-height:1;color:var(--ink)}
.rows-n sup{font-size:.46em;font-weight:600;vertical-align:super;margin-left:1px;color:var(--blue)}
.rows-b b{display:block;font-size:15.5px;font-weight:700;letter-spacing:-.01em}
.rows-b span{display:block;font-size:13.5px;color:var(--ink-50);line-height:1.5;margin-top:4px;max-width:46ch}
.rows--tight .rows-i{grid-template-columns:22px 1fr;gap:14px;padding:15px 0}
.rows--tight .rows-mark{width:22px;height:22px;margin-top:1px}
.rows--tight .rows-mark svg{width:22px;height:22px;stroke:var(--blue);fill:none;stroke-width:1.6}

/* ---- 5. services: a row of work, not six outlined boxes ---- */
.svc-grid{gap:clamp(14px,1.5vw,22px);border-top:1px solid var(--line);padding-top:clamp(20px,2.2vw,30px)}
.svc{background:transparent;border:0;border-radius:0;overflow:visible}
.svc:hover{transform:none;box-shadow:none;border-color:transparent}
.svc-img{aspect-ratio:5/4;border-radius:10px}
.svc-b{padding:14px 0 0;gap:5px}
.svc-b h3{transition:color .25s}
.svc:hover .svc-b h3{color:var(--blue)}
.svc-b p{font-size:13px;color:var(--ink-50)}
.svc .arrow-link{font-size:13.5px;margin-top:2px}

/* ---- 6. devices: full-bleed rule-divided row ---- */
.dev-row{border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.dev{padding:clamp(22px,2.4vw,32px) 12px}
.dev-ph{height:clamp(104px,11vw,142px)}
.dev b{font-size:14.5px;letter-spacing:-.01em}
.dev-sub{display:block;font-size:12px;color:var(--ink-50);margin-top:3px}
.dev:hover{transform:none}
.dev-ph img{transition:transform .6s var(--e)}
.dev:hover .dev-ph img{transform:translateY(-7px) scale(1.035)}
.tag{background:transparent;color:var(--blue);font-weight:600;padding:0;
  top:clamp(10px,1.1vw,16px);transform:translateX(30px);font-size:11.5px;letter-spacing:0}

/* ---- 7. process: one continuous hairline, quieter markers ---- */
.proc{border-top:1px solid var(--line);padding-top:clamp(26px,3vw,38px)}
.proc-i{padding:0 clamp(10px,1.4vw,20px);text-align:left}
.proc-ic{
  width:40px;height:40px;border-radius:0;background:transparent;margin:0 0 14px;
  border-bottom:2px solid var(--blue);align-items:flex-end;padding-bottom:9px;
}
.proc-i:hover .proc-ic{transform:none;background:transparent}
.proc-ic svg{width:23px;height:23px;transition:transform .45s var(--e)}
.proc-i:hover .proc-ic svg{transform:translateY(-3px)}
.proc-i b{font-size:15.5px;letter-spacing:-.012em}
.proc-i:not(:last-child)::after{display:none}
.proc-track{position:relative;height:1px;background:var(--line);margin:0 0 clamp(26px,3vw,38px)}
.proc-track i{position:absolute;inset:0 auto 0 0;background:var(--blue);width:100%;transform:scaleX(0);transform-origin:left;
  transition:transform 1.1s var(--e)}
.proc-track.in i{transform:scaleX(1)}

/* ---- 8. reviews: quotes on rules, not three identical cards ---- */
.rev-grid{gap:0;border-top:1px solid var(--line)}
.rev{
  background:transparent;border:0;border-radius:0;padding:clamp(22px,2.4vw,30px) clamp(18px,2vw,26px);
  border-bottom:1px solid var(--line);border-right:1px solid var(--line);gap:14px;
}
.rev:last-child{border-right:0}
.rev:hover{transform:none;box-shadow:none}
.rev p{font-size:15.5px;color:var(--ink);line-height:1.55;letter-spacing:-.012em}
.rev-who{color:var(--ink-50);font-weight:500;font-size:13px}
.rev-who i{display:none}
.rev-who b{color:var(--ink);font-weight:600}
.stars svg{width:13px;height:13px}

/* ---- 9. FAQ: heading left, questions right ---- */
.faq-split{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(26px,3.6vw,64px);align-items:start}
.faq-split .faq{max-width:none;margin:0}
.faq-aside h2{margin-bottom:14px}
.faq-aside p{font-size:14.5px;color:var(--ink-70);max-width:34ch;line-height:1.6}
.faq-aside .arrow-link{margin-top:18px}
.faq-i:first-child{border-top:1px solid var(--line)}
.faq-q{padding:20px 0;font-size:16.5px;letter-spacing:-.014em;transition:color .22s}
.faq-q:hover{color:var(--blue)}

/* ---- 10. locations: hairline cards, photo gets its own ratio ---- */
.loc{border-radius:0;border:0;border-top:1px solid var(--line);padding-top:16px;background:transparent}
.loc:hover{transform:none;box-shadow:none}
.loc-img{aspect-ratio:3/2;border-radius:10px}
.loc-b{padding:14px 0 0}
.loc-b h3{font-size:17px;letter-spacing:-.014em}

/* ---- 11. why-choose: rows, and the photo breaks its box ---- */
.why-art{background:transparent;padding:0;border-radius:0;margin-top:clamp(24px,2.8vw,34px);position:relative}
.why-art img{width:100%;border-radius:10px}
.why-script{
  left:auto;right:-6px;top:auto;bottom:-14px;background:var(--band-2);
  padding:10px 14px 8px;border-radius:10px;transform:rotate(-2.5deg);
  font-size:clamp(16px,1.7vw,22px);line-height:1.25;
}

/* ---- 12. finish ---- */
.bleed{width:100vw;margin-left:calc(50% - 50vw)}
.rule{height:1px;background:var(--line);width:100%}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{
  outline:2px solid var(--blue);outline-offset:3px;
}
.arrow-link{position:relative}
.arrow-link::after{
  content:"";position:absolute;left:0;right:22px;bottom:-3px;height:1px;background:currentColor;
  transform:scaleX(0);transform-origin:right;transition:transform .42s var(--e);
}
.arrow-link:hover::after{transform:scaleX(1);transform-origin:left}
.prose a:not(.btn):not(.arrow-link){
  color:var(--blue);background-image:linear-gradient(currentColor,currentColor);
  background-size:0% 1px;background-repeat:no-repeat;background-position:0 100%;
  transition:background-size .38s var(--e);
}
.prose a:not(.btn):not(.arrow-link):hover{background-size:100% 1px}
.btn{border-radius:8px;letter-spacing:-.005em}
.btn:hover{transform:translateY(-1px)}
.btn svg{transition:transform .35s var(--e)}
.btn:hover svg{transform:translateX(2px)}
.cta{border-radius:16px}
.stat,.stats{border-radius:0}

/* ---- 13. motion: per-word headline reveal ---- */
.words w{display:inline-block;opacity:0;transform:translateY(.5em) rotate(1.2deg);
  transition:opacity .62s var(--e),transform .72s var(--e)}
.words.in w{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.words w{opacity:1!important;transform:none!important}}

/* ---- 14. responsive for the new components ---- */
@media (max-width:1100px){
  .faq-split{grid-template-columns:1fr}
  .rev{border-right:0}
}
@media (max-width:980px){
  .proc-i{text-align:left}
}
@media (max-width:760px){
  .rows-i{grid-template-columns:1fr;gap:6px}
  .rows-n{font-size:34px}
  .sec-head{flex-direction:column;align-items:flex-start;gap:14px}
  .sec-head .arrow-link{padding-bottom:0}
  .svc-b p{font-size:13.5px}
}

/* ---- 15. craft-layer corrections ---- */
/* the "Popular" flag belongs at the edge of its own tile, not floating over the row */
.tag{left:auto;right:clamp(10px,1.2vw,18px);transform:none}
/* one deliberately filled cell in the locations grid, so the row is not four identical columns */
.loc--cta{border-top:0;background:var(--band);border-radius:12px}
.loc--cta .loc-b{padding:clamp(18px,2vw,24px)}
.loc--cta h3{margin-bottom:8px}
.loc--cta address{margin-bottom:16px;display:block}
/* the stats rows carry the section on their own, so give them air above */
.rows#stats{margin-top:4px}
.rows-n.n{font-variant-numeric:tabular-nums}

/* ---- 16. kill the synthetic glows; let the photography carry the dark sections ---- */
.hero::after{background:linear-gradient(180deg,rgba(255,255,255,.04),transparent 30%,rgba(0,0,0,.35))}
.phero::after{background:none}
.cta::before{background:none}
.cta{border:1px solid rgba(255,255,255,.09)}
.cta h2{font-size:clamp(26px,3.2vw,40px);max-width:16ch}

/* ---- 17. trust bar: left-aligned, icon sized down, type doing the work ---- */
.trust-i{text-align:left;padding:clamp(22px,2.4vw,30px) clamp(14px,1.6vw,22px) clamp(22px,2.4vw,30px) 0}
.trust-i:first-child{padding-left:0}
.trust-i+.trust-i{padding-left:clamp(14px,1.6vw,22px)}
.trust-i svg{width:19px;height:19px;margin:0 0 12px;stroke-width:1.8}
.trust-i b{font-size:14px;letter-spacing:-.012em;line-height:1.3}
.trust-i small{font-size:12.5px;margin-top:4px;line-height:1.4}

/* ---- 18. tiles: hairline cards, the image leads ---- */
.tile{border-radius:12px;border-color:#EAEEF4}
.tile:hover{transform:translateY(-4px);box-shadow:0 12px 26px rgba(16,24,40,.08);border-color:#DCE4EF}
.tile-b h3{letter-spacing:-.014em}

/* ---- 19. team: portraits, not cards ---- */
.team-card{border:0;background:transparent;border-radius:0}
.team-card:hover{transform:none;box-shadow:none}
.team-card .ph{border-radius:10px}
.team-card b{padding:12px 0 2px;font-size:15px;letter-spacing:-.012em}
.team-card small{padding:0}

/* ---- 20. blog cards keep their box but lose the generic lift ---- */
.post{border-radius:12px;border-color:#EAEEF4}
.post:hover{transform:translateY(-4px);box-shadow:0 12px 26px rgba(16,24,40,.08)}
.post-b h3{letter-spacing:-.018em}

@media (max-width:560px){
  .trust-i{padding-left:0!important;padding-right:10px}
  .trust-i+.trust-i{padding-left:14px!important}
}

/* ---- 21. let the hero photograph break the container ---- */
.hero .wrap{grid-template-columns:1.02fr .98fr}
.hero-art{margin-right:calc(-1 * clamp(20px,7vw,150px))}
@media (max-width:980px){.hero-art{margin-right:0}}

/* ---- 22. process: markers sitting on a line that draws itself ---- */
.proc-track{margin-bottom:0}
.proc{border-top:0;padding-top:0}
.proc-i{position:relative;padding:26px clamp(10px,1.4vw,22px) 0 0}
.proc-i::before{
  content:"";position:absolute;top:-3.5px;left:0;width:8px;height:8px;border-radius:50%;
  background:var(--blue);transform:scale(0);transition:transform .5s var(--e);
}
.proc-track.in ~ .proc .proc-i::before{transform:scale(1)}
.proc-track.in ~ .proc .proc-i:nth-child(2)::before{transition-delay:.14s}
.proc-track.in ~ .proc .proc-i:nth-child(3)::before{transition-delay:.28s}
.proc-track.in ~ .proc .proc-i:nth-child(4)::before{transition-delay:.42s}
.proc-track.in ~ .proc .proc-i:nth-child(5)::before{transition-delay:.56s}
.proc-ic{
  width:auto;height:auto;border:0;background:transparent;padding:0;margin:0 0 12px;
  display:block;
}
.proc-ic svg{width:21px;height:21px}
.proc-i b{font-size:16px;font-weight:700;letter-spacing:-.016em}
.proc-i p{font-size:13px;margin-top:6px;max-width:26ch}
@media (prefers-reduced-motion:reduce){.proc-i::before{transform:scale(1)!important}}

/* ---- 23. hovering one item quiets the rest of the row ---- */
@media (hover:hover){
  .svc-grid .svc,.dev-grid .dev,.why-list .rows-i,.rev-grid .rev{transition:opacity .35s var(--e),transform .35s var(--e),padding-left .4s var(--e)}
  .svc-grid:hover .svc,.dev-grid:hover .dev,.rev-grid:hover .rev{opacity:.42}
  .svc-grid:hover .svc:hover,.dev-grid:hover .dev:hover,.rev-grid:hover .rev:hover{opacity:1}
}

/* ---- 24. vertical rhythm: not every section is the same height ---- */
.sec--tight{padding-block:clamp(40px,4.4vw,60px)}
.sec--airy{padding-block:clamp(62px,7.6vw,104px)}

/* ---- 25. reviews: the quote is the point ---- */
.rev p{font-size:clamp(15px,1.25vw,16.5px);line-height:1.5}
.stars{opacity:.9}

/* ---- 26. the craft layer on small screens ---- */
@media (max-width:760px){
  /* one continuous rule across five columns makes no sense once they wrap */
  .proc-track{display:none}
  .proc{gap:0}
  .proc-i{border-top:1px solid var(--line);padding:20px 0 20px 0}
  .proc-i::before{top:-4.5px}
  .proc-i p{max-width:none}
  .trust-i svg{width:17px;height:17px;margin-bottom:9px}
  .faq-aside p{max-width:none}
  .faq-aside .arrow-link{margin-bottom:24px}
  .why-script{position:static;display:inline-block;margin-top:12px;transform:rotate(-2deg)}
  .hero-art{margin-right:0}
}
@media (max-width:560px){
  .rows-i:hover{padding-left:0}
  .sec-head{padding-bottom:16px;margin-bottom:22px}
}

/* ---- 27. the craft layer is loaded last, so any rule it restates for desktop
   must restate the small-screen override too, or it wins there as well.
   (.hero .wrap is set to 1.02fr/.98fr above; without this the hero never stacks.) ---- */
@media (max-width:980px){
  .hero .wrap{grid-template-columns:1fr}
  .hero-art{max-width:520px;margin-right:0}
}

/* ============================================================================
   CORRECTIONS from the design audit
   ========================================================================== */

/* ---- 28. the user's own rule, no ALL-CAPS letterspaced micro-labels, is now
   applied directly to .ft h5 and .drawer h4 above rather than overridden here. ---- */

/* ---- 29. an inner page's own H1 must outrank the sections under it.
   Enlarging .h2 in the craft layer had inverted this. ---- */
.phero h1{font-size:clamp(34px,4.7vw,57px);line-height:1.05;letter-spacing:-.032em;max-width:16ch}

/* ---- 30. section heading tiers, so not every section shouts equally ---- */
.h2--sub{font-size:clamp(23px,2.5vw,32px);font-weight:700;letter-spacing:-.026em}

/* ---- 31. make .h3 real, and stop labels impersonating headings ---- */
h3,.h3{font-size:17px;font-weight:700;letter-spacing:-.006em;line-height:1.3}
.svc-b h3{font-size:16px}
.rows-b b,.proc-i b,.trust-i b,.dev b,.team-card b{line-height:1.3}

/* ---- 32. tracking by optical size, not by tag. Small print needs positive
   tracking in Inter; only display sizes want negative. ---- */
.ubar,.dev-sub,.post-b .meta,.fnote,.ft-base,.brand small,.trust-i small,.crumb{letter-spacing:.012em}
.rev p{letter-spacing:normal}
.rows-b b,.proc-i b,.trust-i b,.dev b,.team-card b,.faq-q,.loc-b h3,.tile-b h3,.post-b h3{letter-spacing:-.006em}

/* ---- 33. leading ramp: narrow columns need more, one-line labels need less ---- */
.svc-b p,.proc-i p,.rows-b span{font-size:13.5px;line-height:1.55}
.faq-a p{line-height:1.62}
@media (max-width:760px){.h1{line-height:1.1}.h2{line-height:1.13}}

/* ---- 34. rag and widow control ---- */
.h1,.h2,.say,.hero-sub,.lead,.faq-aside h2,.cta h2,.phero h1,.rows-b b{text-wrap:balance}
.prose p,.svc-b p,.proc-i p,.rows-b span,.rev p,.faq-a p,.loc-b address,.loc-note,.tile-b p{text-wrap:pretty}

/* ---- 35. measure: ch over-delivers by roughly a third in Inter ---- */
.prose p,ul.ticks{max-width:56ch}
ul.ticks li{font-size:15.5px;line-height:1.55}
.faq-a p{max-width:44ch}
.phero p.lead{max-width:44ch}
.split-copy p{max-width:42ch}
.rows-b span{max-width:38ch}
.cta p{max-width:38ch}
.loc-note{font-size:14.5px;line-height:1.55;color:var(--ink-70);max-width:34ch;margin-bottom:16px}

/* ---- 36. in-flow links had no character at all ---- */
.rows-b span a,.loc-row a,.crumb a,.abox ul a,.ft-base a{
  text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.18em;
  text-decoration-color:rgba(1,113,253,.34);transition:text-decoration-color .2s;
}
.rows-b span a,.abox ul a{color:var(--blue)}
.rows-b span a:hover,.loc-row a:hover,.abox ul a:hover{text-decoration-color:var(--blue)}

/* ---- 37. scroll-progress bar: on-palette, and only once you are reading ---- */
.sprog{height:2px;background:var(--blue);opacity:0;transition:opacity .3s}
.sprog.on{opacity:1}

/* ---- 38. reduced motion: the process line was still animating ---- */
@media (prefers-reduced-motion:reduce){
  .rv,.mask>*,.zoom img,.hero-script u,.proc-i::after,.proc-track i,.words w,.say w{
    opacity:1!important;transform:none!important;transition:none!important;
  }
  .sprog{display:none}
}

/* ---- 39. three container widths instead of one. (Not viewport units: 100vw
   includes the scrollbar and would reintroduce horizontal overflow.) ---- */
.wrap--narrow{max-width:900px}
.wrap--wide{max-width:1400px}

/* ---- 40. commit to the asymmetry instead of decimals that compute to centre ---- */
.loc-why{grid-template-columns:1.32fr .68fr}
.hero .wrap{grid-template-columns:1.18fr .82fr}
@media (max-width:1100px){.loc-why{grid-template-columns:1fr}}

/* ---- 41. let the bench photo run past the gutter, like the hero does ---- */
.why-art{margin-right:calc(-1 * clamp(14px,3.4vw,56px))}
@media (max-width:1100px){.why-art{margin-right:0}}

/* ---- 42. services: three across at 3:2, which is the native ratio of the
   client's photographs, so nothing is cropped and the technician is legible ---- */
.svc-grid{grid-template-columns:repeat(3,1fr);gap:clamp(20px,2.4vw,34px) clamp(18px,2vw,28px)}
.svc-img{aspect-ratio:3/2}
.svc-b h3{font-size:17.5px}
.svc-b p{max-width:40ch}
@media (max-width:900px){.svc-grid{grid-template-columns:repeat(2,1fr)}}
@media (max-width:560px){.svc-grid{grid-template-columns:1fr}}

/* the device strip then becomes the thin index it should be, not a third card row */
.dev-ph{height:clamp(74px,7.4vw,96px)}

/* ---- 43. the handwritten note sits BESIDE the photograph, never on it.
   House rule: client photography is never covered, tinted or obscured. ---- */
.why-art{display:flex;flex-direction:column;align-items:flex-end}
.why-script{
  position:static;background:transparent;padding:0;border-radius:0;
  margin:12px clamp(14px,3.4vw,56px) 0 0;text-align:right;transform:rotate(-1.5deg);
  color:var(--ink-70);
}
/* the pickup panel needs to read as a panel inside a tinted band */
.loc--cta{background:#fff;border:1px solid var(--line)}

/* ============================================================================
   DEFECTS found by the audit — including several the craft layer introduced
   ========================================================================== */

/* ---- 44. the row-dim was firing on the container, gutters included, so every
   card sat at .42 whenever the pointer merely crossed the section. That put
   .svc-b p at roughly 2:1 contrast. Gate it on a card actually being hovered,
   and lift the floor so the quieted cards stay readable. ---- */
@media (hover:hover){
  .svc-grid:hover .svc,.dev-grid:hover .dev,.rev-grid:hover .rev{opacity:1}
  .svc-grid:has(.svc:hover) .svc,.dev-grid:has(.dev:hover) .dev{opacity:.72}
  .svc-grid:has(.svc:hover) .svc:hover,.dev-grid:has(.dev:hover) .dev:hover{opacity:1}
}

/* ---- 45. the hover zoom was dead on every photo: `.zoom.in img{transform:scale(1)}`
   is declared after the hover rules at the same specificity, so it won.
   Move the scale onto a custom property so the two stop fighting. ---- */
.zoom img{--z:1.14;transform:scale(var(--z));transition:transform 1.3s var(--e)}
.zoom.in img{--z:1}
.svc:hover .svc-img img,.loc:hover .loc-img img,.tile:hover .tile-img img,
.post:hover .ph img,.team-card:hover img{--z:1.055;transform:scale(var(--z));transition:transform .8s var(--e)}

/* ---- 46. the focus ring set border-radius on the element, so tabbing to a
   button snapped its 8px corners to 3px. The declaration is deleted from the
   base rule above rather than overridden here. ---- */

/* ---- 47. nothing on the page is visible until JavaScript adds .in. One bad
   asset path after a deploy rendered a blank site. Hidden states now only
   apply once JS has confirmed itself (see the inline script in <head>). ---- */
.rv{opacity:1;transform:none}
.js .rv{opacity:0;transform:translateY(26px)}
.js .rv.in{opacity:1;transform:none}
.mask>*{transform:none}
.js .mask>*{transform:translateY(105%)}
.js .mask.in>*{transform:none}
.zoom img{--z:1}
.js .zoom img{--z:1.14}
.js .zoom.in img{--z:1}
.words w{opacity:1;transform:none}
.js .words w{opacity:0;transform:translateY(.5em) rotate(1.2deg)}
.js .words.in w{opacity:1;transform:none}
.say w{color:var(--ink)}
.js .say w{color:var(--ink-20)}
.js .say w.lit{color:var(--ink)}
.js .say w.blue.lit{color:var(--blue)}
.hero-script u{transform:scaleX(1)}
.js .hero-script u{transform:scaleX(0)}
.js .hero-script.in u{transform:scaleX(1)}
.proc-track i{transform:scaleX(1)}
.js .proc-track i{transform:scaleX(0)}
.js .proc-track.in i{transform:scaleX(1)}
.proc-i::before{transform:scale(1)}
.js .proc-i::before{transform:scale(0)}
.js .proc-track.in ~ .proc .proc-i::before{transform:scale(1)}
@media (prefers-reduced-motion:reduce){
  .js .rv,.js .mask>*,.js .zoom img,.js .words w,.js .hero-script u,
  .js .proc-track i,.js .proc-i::before{
    opacity:1!important;transform:none!important;transition:none!important;
  }
  .js .say w{color:var(--ink)}
  .js .say w.blue{color:var(--blue)}
}

/* ---- 48. every inner page switched design language: the homepage services row
   was de-carded but .tile stayed a white bordered rounded hover-lift card. ---- */
.tile{background:transparent;border:0;border-radius:0;overflow:visible}
.tile:hover{transform:none;box-shadow:none;border-color:transparent}
.tile-img{border-radius:10px;aspect-ratio:3/2}
.tile-b{padding:14px 0 0}
.tile-b h3{font-size:17.5px}
.tile-b p{font-size:13.5px;line-height:1.55;max-width:40ch}
.tiles{gap:clamp(20px,2.4vw,34px) clamp(18px,2vw,28px);border-top:1px solid var(--line);padding-top:clamp(20px,2.2vw,30px)}
.tile-img--contain{background:transparent;padding:clamp(14px,1.8vw,26px)}
.post{background:transparent;border:0;border-radius:0}
.post:hover{transform:none;box-shadow:none}
.post .ph{border-radius:10px;aspect-ratio:3/2}
.post-b{padding:14px 0 0}
.post-grid{gap:clamp(22px,2.6vw,36px) clamp(18px,2vw,28px);border-top:1px solid var(--line);padding-top:clamp(20px,2.2vw,30px)}

/* ---- 49. nine hand-typed colours had crept in beside the fixed token set,
   including three unrelated near-blacks. Everything back onto the tokens. ---- */
.ft{background:var(--dark)}
.svc-img,.tile-img{background:var(--bar)}
.tile{border-color:var(--line)}
.post{border-color:var(--line)}

/* ---- 50. reviews: the rating is stated once in the header, so fifteen
   identical gold stars stop being the loudest thing in the section. One quote
   leads at display size and the other two sit beside it. ---- */
.rev-grid{grid-template-columns:1.5fr 1fr;gap:0}
.rev--lead{grid-row:span 2;border-right:1px solid var(--line);justify-content:center}
.rev--lead p{font-size:clamp(19px,1.85vw,25px);line-height:1.38;letter-spacing:-.022em}
.rev{border-right:0}
.rev-who{margin-top:2px}
@media (max-width:900px){
  .rev-grid{grid-template-columns:1fr}
  .rev--lead{grid-row:auto;border-right:0}
}

/* the lead quote's attribution should follow its quote, not float to the bottom */
.rev--lead{justify-content:flex-start}
.rev--lead p{flex:0 1 auto}
.rev--lead .rev-who{margin-top:14px}

/* ============================================================================
   FINAL PASS — issues the adversarial verifiers raised against the live files
   ========================================================================== */

/* ---- 51. the row hover-dim is gone entirely. Even gated and floored at .72 it
   put 13.5px #667085 card copy under the 4.5:1 contrast minimum, and the card
   already signals hover three other ways (title colour, image zoom, arrow).
   A decorative effect is not worth an accessibility regression. ---- */
@media (hover:hover){
  .svc-grid:hover .svc,.dev-grid:hover .dev,.rev-grid:hover .rev,
  .svc-grid:has(.svc:hover) .svc,.dev-grid:has(.dev:hover) .dev{opacity:1}
}

/* ---- 52. the hero photograph had three treatments stacked on it: a screen
   blend, a radial mask and a 35% black wash. The wash is gone; the blend and
   mask stay because the source is a JPEG on black and needs both. ---- */
.hero::after{background:none}

/* ---- 53. a blue underline at 34% alpha is invisible on the near-black
   footer and page heroes. Links in dark context get a light one. ---- */
.crumb a,.ft-base a{text-decoration-color:rgba(255,255,255,.34)}
.crumb a:hover,.ft-base a:hover{text-decoration-color:#fff}

/* ---- 54. the three container widths were declared and then never used, so
   every section on the page still measured the same 1240px. ---- */
.faq-split,.prose,.say{max-width:var(--maxw-narrow,900px)}
.say{max-width:none}
.say--wide{max-width:900px}
.rich .prose{max-width:none}
.dev-row{max-width:var(--maxw-wide,1400px);margin-inline:auto}

/* ---- 55. the base focus rule still set an explicit radius; the later one
   corrects it, but leaving both means editing the wrong one does nothing. ---- */

/* ============================================================================
   CLIENT ROUND 2 (28 Sep 2026)
   ========================================================================== */

/* ---- 56. hero restored to the v1 gradient version, at the client's request.
   Expressed in the current token set; the two light washes and the headline
   gradient's pale end are tints of --blue, declared as tokens below. ---- */
:root{
  --wash-1:#D8E7F6;   /* v1 hero gradient top    */
  --wash-2:#E7F1FA;   /* v1 hero gradient middle */
  --blue-pale:#7FB5FF;/* pale end of the headline gradient */
}
.hero.hero--air{
  background:linear-gradient(180deg,var(--wash-1) 0%,var(--wash-2) 58%,#fff 100%);
  color:var(--ink);text-align:center;overflow:hidden;
  padding:clamp(52px,6.4vw,84px) 0 0;
}
.hero.hero--air::after{display:none}
.hero.hero--air .wrap{
  display:block;grid-template-columns:none;min-height:0;padding-block:0;text-align:center;
}
.hero.hero--air h1{
  color:var(--ink);max-width:16ch;margin:20px auto 0;
  font-size:clamp(38px,5.4vw,72px);line-height:1.04;letter-spacing:-.035em;
}
.hero.hero--air .lead{color:var(--ink-70);max-width:54ch;margin:22px auto 0}
.hero.hero--air .hero-cta{justify-content:center;margin-top:34px}
.hero.hero--air .btn--line{background:#fff}
.eyebrow{
  display:inline-flex;align-items:center;gap:8px;
  font-size:13px;font-weight:600;letter-spacing:.075em;text-transform:uppercase;color:var(--blue);
}
.eyebrow svg{width:15px;height:15px;stroke:var(--blue);fill:none;stroke-width:1.7;flex:none}
.chip-row{display:flex;flex-wrap:wrap;gap:10px 22px}
.hero-chips{justify-content:center;margin-top:32px}
.chip{
  display:inline-flex;align-items:center;gap:8px;
  font-size:12.5px;letter-spacing:.055em;text-transform:uppercase;
  color:var(--ink-50);white-space:nowrap;font-weight:500;
}
.chip svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:1.7;flex:none}
.hero-visual{margin-top:clamp(28px,4.2vw,54px);padding-bottom:clamp(18px,2.8vw,38px)}
.hero-visual img{
  width:min(880px,90%);margin:0 auto;display:block;height:auto;
  filter:drop-shadow(0 34px 60px rgba(25,55,105,.2));
}
/* the pale-blue wash is light, so the sticky header needs its own edge again */
.hero.hero--air + .trust{border-top:0}

/* animated gradient headline word.
   NOTE: never animate background-position here — Chromium stops painting clipped text. */
.grad-text{
  background-image:linear-gradient(95deg,var(--blue-dark) 5%,var(--blue) 45%,var(--blue-pale) 95%);
  -webkit-background-clip:text;background-clip:text;
  color:transparent;-webkit-text-fill-color:transparent;
}
.rotator .word{display:inline-block}
.word-out{animation:wordOut .38s var(--e) forwards}
.word-in{animation:wordIn .5s var(--e)}
@keyframes wordOut{to{opacity:0;transform:translateY(-18px)}}
@keyframes wordIn{from{opacity:0;transform:translateY(20px)}}
.bob{animation:bob 7s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-13px)}}
@media (prefers-reduced-motion:reduce){
  .bob{animation:none!important}
  .word-out,.word-in{animation:none!important}
}
@media (max-width:760px){
  .hero.hero--air h1{font-size:clamp(32px,8.4vw,44px)}
  .hero-chips{gap:8px 16px}
  .chip{font-size:11.5px}
}

/* ---- 57. stats as a horizontal row, with the social accounts under it ---- */
.statrow{
  display:grid;grid-template-columns:repeat(4,1fr);gap:0;
  border-top:1px solid var(--line);border-bottom:1px solid var(--line);
}
.statrow-i{padding:clamp(26px,3vw,38px) clamp(16px,2vw,28px);position:relative}
.statrow-i+.statrow-i::before{content:"";position:absolute;left:0;top:clamp(26px,3vw,38px);bottom:clamp(26px,3vw,38px);width:1px;background:var(--line)}
.statrow-n{
  display:block;font-size:clamp(32px,3.9vw,50px);font-weight:700;letter-spacing:-.04em;
  line-height:1;font-variant-numeric:tabular-nums;
}
.statrow-i b{display:block;font-size:16px;font-weight:700;letter-spacing:-.012em;margin-top:12px;line-height:1.3}
.statrow-i small{display:block;font-size:14px;color:var(--ink-50);margin-top:4px}

.socialrow{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-bottom:1px solid var(--line)}
.social-i{
  display:flex;align-items:center;gap:14px;padding:22px clamp(16px,2vw,28px);position:relative;
  transition:background .25s var(--e);
}
.social-i+.social-i::before{content:"";position:absolute;left:0;top:18px;bottom:18px;width:1px;background:var(--line)}
.social-i:hover{background:var(--blue-soft)}
.social-i svg{width:26px;height:26px;fill:var(--ink);flex:none;transition:fill .25s}
.social-i:hover svg{fill:var(--blue)}
.social-b b{display:block;font-size:16px;font-weight:700;letter-spacing:-.012em}
.social-b small{display:block;font-size:14px;color:var(--ink-50);margin-top:2px}

/* ---- 58. why-choose now owns its section: rows beside the bench photo ---- */
.why-split{display:grid;grid-template-columns:1.12fr .88fr;gap:clamp(28px,3.8vw,56px);align-items:start}
.why-split .why-art{margin-top:0;margin-right:calc(-1 * clamp(14px,3.4vw,56px))}

/* ---- 59. client round 2: everything reads a size up ---- */
body{font-size:17px}
.lead{font-size:clamp(17px,1.35vw,19px);line-height:1.55}
.nav>li>a{font-size:15.5px}
.drop a{font-size:15px}
.btn{font-size:16px;padding:14px 24px}
.ubar{font-size:13.5px}
.arrow-link{font-size:15.5px}

.trust .wrap{grid-template-columns:repeat(6,1fr)}
.trust-i{padding:clamp(28px,3.2vw,40px) clamp(16px,1.8vw,26px) clamp(28px,3.2vw,40px) 0}
.trust-i svg{width:26px;height:26px;margin-bottom:14px;stroke-width:1.7}
.trust-i b{font-size:16.5px;line-height:1.3}
.trust-i small{font-size:14px;margin-top:5px}

.svc-b h3{font-size:19px}
.svc-b p{font-size:15px;line-height:1.55;max-width:38ch}
.tile-b h3{font-size:19px}
.tile-b p{font-size:15px;line-height:1.55}
.dev b{font-size:16px}
.dev-sub{font-size:13.5px}
.rows-b b{font-size:17px}
.rows-b span{font-size:15px;line-height:1.55;max-width:40ch}
.proc-i b{font-size:18px}
.proc-i p{font-size:15px;line-height:1.55;max-width:28ch}
.proc-ic svg{width:25px;height:25px}
.loc-b h3{font-size:19px}
.loc-b address,.loc-row{font-size:15px}
.rev p{font-size:clamp(16px,1.3vw,17.5px)}
.rev--lead p{font-size:clamp(20px,2vw,27px)}
.rev-who{font-size:14.5px}
.faq-q{font-size:18px;padding:22px 0}
.faq-a p{font-size:16px;line-height:1.62;max-width:46ch}
.faq-aside p{font-size:16px}
.prose p,ul.ticks li{font-size:17px;line-height:1.62}
.prose h2{font-size:clamp(24px,2.5vw,32px)}
.prose h3{font-size:19px}
.abox h4{font-size:17.5px}
.abox p,.abox ul{font-size:15px}
.post-b h3{font-size:20px}
.post-b p{font-size:15px}
.post-b .meta{font-size:13px}
.team-card b{font-size:16.5px}
.team-card small{font-size:13.5px}
.sym span{font-size:15px;padding:9px 17px}
.ft{font-size:15.5px}
.ft-base{font-size:14px}
.cta p{font-size:16.5px}
.f label{font-size:14px}
.f input,.f select,.f textarea{font-size:16px}

/* ---- 60. footer gains the areas column ---- */
.ft-top{grid-template-columns:1.5fr 1fr 1fr 1fr 1.25fr}

@media (max-width:1100px){
  .why-split{grid-template-columns:1fr}
  .why-split .why-art{margin-right:0}
  .statrow{grid-template-columns:repeat(2,1fr)}
  .statrow-i:nth-child(3)::before{display:none}
  .ft-top{grid-template-columns:1fr 1fr}
}
@media (max-width:760px){
  body{font-size:16.5px}
  .socialrow{grid-template-columns:1fr}
  .social-i+.social-i::before{left:0;right:0;top:0;bottom:auto;width:auto;height:1px}
  .ft-top{grid-template-columns:1fr}
}
@media (max-width:560px){
  .statrow{grid-template-columns:1fr}
  .statrow-i+.statrow-i::before{left:0;right:0;top:0;bottom:auto;width:auto;height:1px}
}

/* ============================================================================
   CLIENT ROUND 3 (28 Sep 2026)
   "as the screen gets bigger, use more on the left and right" + everything
   two sizes up, without the trust-bar and process labels breaking onto a
   ragged second line.
   ========================================================================== */

/* ---- 61. the container opens up on large monitors instead of sitting in a
   fixed 1240px column with dead space either side ---- */
@media (min-width:1360px){ :root{--maxw:1330px;--maxw-wide:1420px} }
@media (min-width:1560px){ :root{--maxw:1450px;--maxw-wide:1540px} }
@media (min-width:1800px){ :root{--maxw:1580px;--maxw-wide:1680px} }
@media (min-width:2100px){ :root{--maxw:1680px;--maxw-wide:1780px} }
/* the horizontal strips get the wider measure, the reading columns do not */
.trust .wrap,.proc-track,.proc,.statrow,.socialrow{max-width:var(--maxw-wide,1400px);margin-inline:auto}
.trust .wrap{padding-inline:24px}

/* ---- 62. trust bar: labels stay on one line and the row stays aligned.
   The type scales with the viewport so it is never wider than its cell. ---- */
.trust-i b{font-size:clamp(14.5px,1.06vw,17.5px);line-height:1.25}
.trust-i small{font-size:clamp(12.5px,.94vw,15.5px);line-height:1.35;margin-top:6px}
.trust-i svg{width:clamp(22px,1.7vw,29px);height:clamp(22px,1.7vw,29px);margin-bottom:15px}
.trust-i{padding-block:clamp(26px,3vw,40px)}
.trust .wrap{grid-template-columns:repeat(6,1fr)}
.trust-i::before{display:none}
.trust-i+.trust-i::before{display:block}
@media (max-width:1099px){
  .trust .wrap{grid-template-columns:repeat(3,1fr)}
  .trust-i:nth-child(3n+1)::before{display:none}
}
@media (max-width:640px){
  .trust .wrap{grid-template-columns:repeat(2,1fr)}
  .trust-i:nth-child(3n+1)::before{display:block}
  .trust-i:nth-child(odd)::before{display:none}
}

/* ---- 63. repair process: same treatment, wider and a size up ---- */
.proc-i b{font-size:clamp(16px,1.2vw,20px);line-height:1.3}
.proc-i p{font-size:clamp(14.5px,1.02vw,17px);line-height:1.55;max-width:30ch}
.proc-ic svg{width:clamp(23px,1.75vw,29px);height:clamp(23px,1.75vw,29px)}
.proc-i{padding-right:clamp(12px,1.6vw,28px)}

/* ---- 64. two sizes up, everywhere ---- */
body{font-size:19px}
.lead{font-size:clamp(18px,1.5vw,22px);line-height:1.52}
.h3,h3{font-size:19px}
.nav>li>a{font-size:16.5px}
.drop a{font-size:16px}
.btn{font-size:17px;padding:15px 26px}
.ubar{font-size:14.5px}
.arrow-link{font-size:16.5px}
.eyebrow{font-size:14.5px}
.chip{font-size:14px}
.chip svg{width:16px;height:16px}

.svc-b h3{font-size:21px}
.svc-b p{font-size:17px;line-height:1.52;max-width:36ch}
.svc .arrow-link{font-size:16px}
.tile-b h3{font-size:21px}
.tile-b p{font-size:17px;line-height:1.52}
.dev b{font-size:18px}
.dev-sub{font-size:15px}
.rows-b b{font-size:19px}
.rows-b span{font-size:17px;line-height:1.52;max-width:38ch}
.rows--tight .rows-mark svg{width:25px;height:25px}

.statrow-n{font-size:clamp(34px,4.1vw,54px)}
.statrow-i b{font-size:18px}
.statrow-i small{font-size:16px;line-height:1.4}
.social-b b{font-size:18px}
.social-b small{font-size:16px}
.social-i svg{width:29px;height:29px}

.loc-b h3{font-size:21px}
.loc-b address,.loc-row,.loc-note{font-size:17px}
.rev p{font-size:clamp(17px,1.4vw,19.5px)}
.rev--lead p{font-size:clamp(21px,2.1vw,29px)}
.rev-who{font-size:16px}
.faq-q{font-size:20px;padding:24px 0}
.faq-a p{font-size:18px;line-height:1.6;max-width:44ch}
.faq-aside p{font-size:18px}
.prose p,ul.ticks li{font-size:19px;line-height:1.6}
.prose p,ul.ticks{max-width:52ch}
.prose h2{font-size:clamp(26px,2.7vw,35px)}
.prose h3{font-size:21px}
.abox h4{font-size:19px}
.abox p,.abox ul{font-size:17px}
.post-b h3{font-size:22px}
.post-b p{font-size:17px}
.post-b .meta{font-size:14px}
.team-card b{font-size:18px}
.team-card small{font-size:15px}
.sym span{font-size:17px;padding:10px 19px}
.ft{font-size:17px}
.ft h5{font-size:15.5px}
.ft-base{font-size:15px}
.cta p{font-size:18px}
.crumb{font-size:14.5px}
.f label{font-size:15px}
.f input,.f select,.f textarea{font-size:17px}
.say{font-size:clamp(21px,2.6vw,33px)}

/* headings keep their lead over the larger body copy */
.h1{font-size:clamp(38px,5.2vw,66px)}
.h2{font-size:clamp(30px,4vw,49px)}
.h2--sub{font-size:clamp(24px,2.6vw,34px)}
.phero h1{font-size:clamp(35px,4.8vw,59px)}
.hero.hero--air h1{font-size:clamp(39px,5.5vw,74px)}

/* the nav has more to carry now, so give it room before it collapses */
@media (max-width:1180px) and (min-width:981px){
  .nav{gap:20px}
  .nav>li>a{font-size:15.5px}
  .hdr .btn{font-size:15.5px;padding:12px 18px}
}
@media (max-width:760px){
  body{font-size:18px}
  .prose p,ul.ticks li{font-size:18px}
  .faq-q{font-size:18px}
  .faq-a p{font-size:17px}
}

/* ---- 65. two overflow defects introduced by block 61/62, both measured ----

   1100px: `repeat(6,1fr)` is really `minmax(auto,1fr)`, and `auto` floors each
   track at min-content. Adding white-space:nowrap to the labels raised that
   floor above the available track width, so the grid pushed past the viewport.
   minmax(0,1fr) lets the tracks shrink, and nowrap now only applies from the
   width where the labels genuinely fit.

   1360px: .why-art breaks out of the gutter by up to 3.4vw, but block 61 widened
   the container and left only the 24px page padding to break into. The breakout
   is now capped at that gutter instead of a viewport percentage. */
.trust .wrap{grid-template-columns:repeat(6,minmax(0,1fr))}
@media (max-width:1199px){
  .trust .wrap{grid-template-columns:repeat(3,minmax(0,1fr))}
  .trust-i::before{display:none}
  .trust-i:not(:nth-child(3n+1))::before{display:block}
}
@media (min-width:1200px){
  .trust-i b,.trust-i small{white-space:nowrap}
}
@media (max-width:1099px){
  .trust .wrap{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media (max-width:640px){
  .trust .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}
  .trust-i b,.trust-i small{white-space:normal}
  .trust-i::before{display:none}
  .trust-i:nth-child(even)::before{display:block}
}
.why-art{margin-right:calc(-1 * clamp(0px,3.4vw,24px))}
@media (max-width:1100px){.why-art{margin-right:0}}

/* ---- 66. block 58's `.why-split .why-art` outranks the `.why-art` cap in
   block 65, so the 3.4vw breakout survived. Same specificity, applied last.
   The arithmetic confirms it was the only offender: at 1360px the container is
   1330 wide, leaving 15px of gutter plus 24px of padding = 39px to break into,
   while 3.4vw asked for 46px — exactly the 7px that overflowed. At 1200px it
   asked for 41px against 24px available, exactly the 17px seen there. */
.why-split .why-art{margin-right:calc(-1 * clamp(0px,3.4vw,24px))}
@media (max-width:1100px){.why-split .why-art{margin-right:0}}

/* ---- 67. team grid: the trailing row centres instead of hanging left ---- */
.team-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:clamp(16px,1.8vw,24px)}
.team-card{flex:0 1 calc((100% - 3 * clamp(16px,1.8vw,24px)) / 4)}
@media (max-width:1100px){.team-card{flex-basis:calc((100% - 2 * clamp(16px,1.8vw,24px)) / 3)}}
@media (max-width:760px){.team-card{flex-basis:calc((100% - clamp(16px,1.8vw,24px)) / 2)}}
@media (max-width:420px){.team-card{flex-basis:100%}}

/* ---- 68. one full-width header panel instead of six little dropdowns.
   Hovering anywhere in the nav opens it; every top-level destination is there,
   with its sub-pages under it in smaller type. ---- */
.mega{
  position:absolute;left:0;right:0;top:100%;z-index:89;
  background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line);
  box-shadow:0 26px 52px rgba(16,24,40,.11);
  opacity:0;visibility:hidden;transform:translateY(-10px);
  transition:opacity .26s var(--e),transform .28s var(--e),visibility .28s;
  max-height:min(46vh,540px);overflow-y:auto;overscroll-behavior:contain;
}
.mega.open{opacity:1;visibility:visible;transform:none}
.mega-grid{
  display:grid;grid-template-columns:repeat(6,minmax(0,1fr));
  gap:clamp(18px,2vw,34px);
  min-height:clamp(210px,30vh,380px);
  padding:clamp(26px,3vw,40px) 0 clamp(30px,3.4vw,46px);
  align-content:start;
}
.mega-col{display:flex;flex-direction:column;gap:2px;min-width:0}
.mega-top{
  font-size:17.5px;font-weight:700;letter-spacing:-.016em;color:var(--ink);
  padding:6px 0 10px;margin-bottom:6px;border-bottom:1px solid var(--line);
  transition:color .2s;
}
.mega-top:hover{color:var(--blue)}
.mega-sub{
  font-size:14.5px;color:var(--ink-70);padding:6px 0;line-height:1.35;
  transition:color .2s,padding-left .28s var(--e);
}
.mega-sub:hover{color:var(--blue);padding-left:5px}
.mega-all{color:var(--blue);font-weight:600;margin-top:4px}
/* the old per-item dropdowns are replaced by the panel on desktop */
@media (min-width:981px){ .drop{display:none} }
/* without JS the panel still opens, just on the whole header */
.no-js .hdr:hover .mega{opacity:1;visibility:visible;transform:none}
@media (max-width:980px){ .mega{display:none} }
@media (max-width:1240px){
  .mega-grid{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:clamp(20px,2.4vw,30px)}
}

/* ---- 69. the panel was landing at 46% of the viewport; the brief was 30-40%.
   Tighter link rhythm and padding bring it into range without clipping, and
   the Mac Repair list (the tallest column) splits in two so the panel does not
   grow with the service count. ---- */
.mega{max-height:min(42vh,470px)}
.mega-grid{
  min-height:0;
  padding:clamp(20px,2.2vw,30px) 0 clamp(22px,2.4vw,34px);
  gap:clamp(16px,1.7vw,28px);
}
.mega-top{font-size:17px;padding:4px 0 8px;margin-bottom:4px}
.mega-sub{font-size:14.5px;padding:3.5px 0}
.mega-all{margin-top:6px}
.mega-col--split .mega-list{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(12px,1.2vw,20px)}
@media (max-width:1240px){
  .mega-col--split .mega-list{grid-template-columns:1fr}
}

.mega-grid{grid-template-columns:.8fr .8fr 2fr 1fr 1.25fr 1fr}
.mega-list{display:block}
@media (max-width:1240px){.mega-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}

/* ---- 70. below 1240px the panel was falling to two rows of three and getting
   clipped by its own max-height. Six columns all the way down to the drawer
   breakpoint keeps it one row, so it never needs to scroll. ---- */
@media (max-width:1240px) and (min-width:981px){
  .mega-grid{grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(12px,1.3vw,20px)}
  .mega-col--split .mega-list{grid-template-columns:1fr}
  .mega-top{font-size:15.5px}
  .mega-sub{font-size:13.5px;padding:3px 0}
}
/* narrow laptops are short as well as narrow, so 42vh is not enough room for
   the same six columns; give the panel a little more there rather than scroll */
@media (max-width:1240px) and (min-width:981px){ .mega{max-height:min(52vh,470px)} }

/* ============================================================================
   CLIENT ROUND 4 (23 Oct 2026)
   ========================================================================== */

/* ---- 71. repair gallery: the client's before and after frames are different
   shots, not the same shot, so they are shown as a labelled pair rather than a
   wipe. A wipe silently implies the two frames line up, and these do not. ---- */
.gal-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(20px,2.4vw,34px)}
.gal{margin:0}
.gal-pair{display:grid;grid-template-columns:1fr 1fr;gap:4px;border-radius:12px;overflow:hidden;background:var(--bar)}
.gal-shot{position:relative;aspect-ratio:4/3;overflow:hidden}
.gal-shot img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s var(--e)}
.gal:hover .gal-shot img{transform:scale(1.04)}
.gal-shot span{
  position:absolute;top:10px;left:10px;z-index:2;font-size:12.5px;font-weight:600;letter-spacing:.02em;
  padding:5px 11px;border-radius:100px;background:rgba(255,255,255,.93);color:var(--ink);
}
.gal-shot:last-child span{background:var(--blue);color:#fff}
.gal figcaption{display:flex;flex-direction:column;gap:3px;padding:14px 0 0}
.gal figcaption b{font-size:18px;letter-spacing:-.014em}
.gal figcaption span{font-size:15px;color:var(--ink-50)}
@media (max-width:760px){
  .gal-grid{grid-template-columns:1fr}
}

/* ---- 72. payment, instalment and delivery marks.
   These are third-party brand lockups, several with their own background
   colour, so each sits in its own white tile at a fixed height rather than
   being recoloured or cut out. ---- */
.pay-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,3vw,46px);
  border-top:1px solid var(--line);padding-top:clamp(24px,2.8vw,36px)}
.pay-col h3{font-size:18px;margin-bottom:14px}
.pay-note{font-size:15px;color:var(--ink-50);line-height:1.55;margin:16px 0 12px;max-width:40ch}
.pay-note a{color:var(--blue);text-decoration:underline;text-underline-offset:.18em;
  text-decoration-color:rgba(1,113,253,.34);transition:text-decoration-color .2s}
.pay-note a:hover{text-decoration-color:var(--blue)}
.logo-wall{display:flex;flex-wrap:wrap;gap:10px}
.logo{
  display:flex;align-items:center;justify-content:center;
  width:84px;height:52px;padding:8px;background:#fff;
  border:1px solid var(--line);border-radius:9px;
  transition:border-color .25s,transform .25s var(--e);
}
.logo:hover{border-color:#D7E2F2;transform:translateY(-2px)}
.logo img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain}
.logo--sm{width:70px;height:44px;padding:6px}
@media (max-width:1100px){
  .pay-grid{grid-template-columns:1fr 1fr}
  .pay-col:last-child{grid-column:1/-1}
}
@media (max-width:640px){
  .pay-grid{grid-template-columns:1fr}
  .pay-col:last-child{grid-column:auto}
}
/* the marks were reading too small inside their tiles */
.pay-grid{grid-template-columns:1fr 1.35fr 1fr}
.logo{width:98px;height:60px;padding:9px}
.logo--sm{width:82px;height:50px;padding:7px}
@media (max-width:1100px){.pay-grid{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.pay-grid{grid-template-columns:1fr}}

/* ---- 73. the device strip now carries eight devices ---- */
.dev-grid{grid-template-columns:repeat(8,minmax(0,1fr))}
.dev{padding-inline:clamp(6px,0.8vw,14px)}
.dev b{font-size:clamp(14px,1.05vw,17px)}
.dev-sub{font-size:clamp(12px,.9vw,14px)}
.dev-ph{height:clamp(62px,6.2vw,86px)}
@media (max-width:1240px){
  .dev-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
  .dev:nth-child(4n+1)::before{display:none}
}
@media (max-width:620px){
  .dev-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .dev:nth-child(4n+1)::before{display:block}
  .dev:nth-child(odd)::before{display:none}
}

/* ---- 74. model support tables ---- */
.dev-block{display:grid;grid-template-columns:.78fr 1.22fr;gap:clamp(24px,3.2vw,52px);align-items:center;
  margin-bottom:clamp(24px,2.8vw,38px)}
.dev-block-art{display:flex;align-items:center;justify-content:center;padding:clamp(10px,1.4vw,22px)}
.dev-block-art img{max-width:100%;max-height:230px;width:auto;height:auto;object-fit:contain}
.dev-block-copy .sym{margin:16px 0 20px}
.mtable{border-top:1px solid var(--line)}
.mtable table{width:100%;border-collapse:collapse;font-size:16px}
.mtable th,.mtable td{text-align:left;padding:13px 16px 13px 0;border-bottom:1px solid var(--line);vertical-align:top}
.mtable thead th{
  font-size:14px;font-weight:600;color:var(--ink-50);letter-spacing:.012em;
  padding-top:14px;padding-bottom:10px;
}
.mtable tbody th{font-weight:600;letter-spacing:-.006em;width:42%}
.mtable td:nth-child(2){color:var(--ink-70);width:18%;white-space:nowrap}
.mtable code{
  font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14.5px;
  color:var(--ink-70);letter-spacing:.01em;
}
.mtable tbody tr{transition:background .2s}
.mtable tbody tr:hover{background:rgba(1,113,253,.035)}
.mtable-more summary{
  list-style:none;cursor:pointer;padding:15px 0;font-size:16px;font-weight:600;color:var(--blue);
  display:flex;align-items:center;gap:9px;border-bottom:1px solid var(--line);
}
.mtable-more summary::-webkit-details-marker{display:none}
.mtable-more summary::after{
  content:"";width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;
  transform:rotate(45deg) translateY(-2px);transition:transform .25s var(--e);
}
.mtable-more[open] summary::after{transform:rotate(-135deg) translateY(-2px)}
.mtable-more summary:hover{color:var(--blue-dark)}
.mtable-more[open] summary{border-bottom-color:transparent}
.mtable-more table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
@media (max-width:860px){
  .dev-block{grid-template-columns:1fr;gap:18px}
  .dev-block-art{justify-content:flex-start;padding-left:0}
  .dev-block-art img{max-height:150px}
  .mtable table{font-size:15px}
  .mtable th,.mtable td{padding:11px 10px 11px 0}
  .mtable tbody th{width:44%}
  .mtable td:nth-child(2){width:20%}
  .mtable code{font-size:13.5px}
}
@media (max-width:520px){
  .mtable table,.mtable tbody,.mtable tr,.mtable th,.mtable td{display:block;width:auto}
  .mtable thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
  .mtable tbody tr{padding:12px 0;border-bottom:1px solid var(--line)}
  .mtable th,.mtable td{border:0;padding:0 0 3px}
  .mtable tbody th{font-size:16px}
  .mtable td:nth-child(2){white-space:normal}
}
.dev-block-cta{display:flex;align-items:center;gap:clamp(14px,1.8vw,26px);flex-wrap:wrap}

/* ============================================================================
   CLIENT ROUND 5 (26 Oct 2026) — alignment
   ========================================================================== */

/* ---- 75. the social row was three columns carrying five platforms, so it
   broke 3 + 2 and the two on the second row sat at the left of very wide
   cells. Five columns puts them all on one line, evenly spaced. ---- */
.socialrow{grid-template-columns:repeat(5,minmax(0,1fr))}
.social-i{gap:12px;padding-inline:clamp(12px,1.4vw,22px)}
.social-i:first-child{padding-left:0}
.social-b b{font-size:17px}
.social-b small{font-size:15px}
.social-i svg{width:26px;height:26px}
@media (max-width:1240px){
  .socialrow{grid-template-columns:repeat(3,minmax(0,1fr))}
  .social-i:nth-child(3n+1)::before{display:none}
  .social-i:nth-child(3n+1){padding-left:0}
}
@media (max-width:760px){
  .socialrow{grid-template-columns:1fr}
  .social-i{padding-left:0}
  .social-i+.social-i::before{left:0;right:0;top:0;bottom:auto;width:auto;height:1px}
}

/* ---- 76. block 54 capped .faq-split at the narrow measure but never centred
   it, so on a wide monitor the whole FAQ sat against the left edge with ~650px
   of dead space on the right. It is centred now, and a little wider, since the
   answers have their own measure cap anyway. ---- */
.faq-split{max-width:min(1180px,100%);margin-inline:auto;grid-template-columns:.75fr 1.25fr}
@media (max-width:1100px){.faq-split{grid-template-columns:1fr}}

/* ---- 77. the header panel should never scroll. It was capped at 42vh with
   overflow-y:auto, so on a shorter window the menu grew a scrollbar of its
   own, which is a horrible thing to hand a visitor. It sizes to its content
   now and grows sideways instead: Devices splits into two columns the way Mac
   Repair already did, and the column widths are rebalanced to suit. Only a
   genuinely short viewport still gets a scroll, as a last resort. ---- */
.mega{max-height:none;overflow:visible}
.mega-grid{grid-template-columns:.62fr .62fr 1.75fr 1.5fr 1.2fr .9fr}
@media (max-height:620px){
  .mega{max-height:calc(100vh - 96px);overflow-y:auto}
}
@media (max-width:1240px) and (min-width:981px){
  .mega{max-height:none;overflow:visible}
  .mega-grid{grid-template-columns:repeat(6,minmax(0,1fr))}
  .mega-col--split .mega-list{grid-template-columns:1fr}
}
/* Home and About are a single word each; give that width to the lists that need it */
.mega-grid{grid-template-columns:.46fr .52fr 2fr 1.62fr 1.18fr .86fr}

/* ------------------------------------------------------------------ round 6 */
/* Justified body copy, everywhere text runs onto more than one line. A single
   line is unaffected either way, because justification never stretches the last
   line of a paragraph, so this can be applied broadly and safely. Headings,
   chips, buttons and the handwriting are left alone. */
.prose p, .prose li,
.split-copy > p:not(.script),
.faq-a p, .proc-i p, .tile-b p, .abox p, .dir p, .loc-copy p, .post p,
.dev-block-copy p, .sec-head p, .phero p.lead, .nap .b,
.why-copy p, .rows-b span, .cta p, .svc p{text-align:justify;hyphens:auto;-webkit-hyphens:auto}
/* centred blocks stay centred, and the handwriting is never justified */
.sec-head--center p, .sec-head--c p, .head-c p, .cta--c p,
.script, .phero-script, .why-script{text-align:center}
.script, .phero-script, .why-script{text-align:inherit}
/* Footer branches: name on its own line, number under it */
.ft-branch{display:flex;flex-direction:column;gap:2px}
.ft-branch b{color:#fff;font-weight:600}
.ft-branch a{opacity:.72}

/* The second service centre, named under the team grid */
.team-note{margin-top:22px;padding-top:18px;border-top:1px solid var(--line);
  color:var(--ink-70);max-width:72ch}
.team-note b{color:var(--ink)}

/* Device blocks: the 230px height cap left every portrait device marooned in a
   landscape box (iPhone filled 10% of it, iPad 24%, the iMac 38%). Give them the
   height instead, and restate the small-screen cap, because this layer loads last. */
.dev-block-art img{max-height:300px}
.dev-block{min-height:330px}
@media (max-width:860px){
  .dev-block-art img{max-height:170px}
  .dev-block{min-height:0}
}

/* The air hero paints .btn--line white, which outranks .btn--line:hover and left
   the hover state white text on a white button. Restate it at matching weight. */
.hero.hero--air .btn--line:hover{background:var(--ink);color:#fff;box-shadow:inset 0 0 0 1px var(--ink)}

/* The polo in the old photo still carried "Fix Your Mac, Fast & Reliable". The
   tagline is "WE FIX, YOU RELAX" now, so the line itself does the job the photo
   was doing. Set on the dark panel the site already uses for its CTA block. */
.tagline{background:var(--bar);border-radius:var(--r);color:#fff;
  padding:clamp(30px,4vw,54px) clamp(26px,3.4vw,46px);position:relative;overflow:hidden}
.tagline::after{content:"";position:absolute;inset:0;
  background:radial-gradient(74% 100% at 88% 0%,rgba(1,113,253,.34),transparent 68%);
  pointer-events:none}
.tagline-t{position:relative;z-index:1;font-weight:800;letter-spacing:-.022em;line-height:1.04;
  font-size:clamp(34px,4.6vw,58px)}
.tagline-t em{font-style:normal;color:var(--blue-pale,#7FB5FF)}
.tagline-s{position:relative;z-index:1;margin-top:clamp(14px,1.6vw,20px);
  color:rgba(255,255,255,.62);font-size:15px;font-weight:500;letter-spacing:0}
/* inside the dark page hero the panel would disappear, so lift it off the background */
.phero .tagline{background:rgba(255,255,255,.055);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}

/* Before and after, side by side and labelled. Not a drag-to-compare wipe: the two
   frames are separate photographs, and sliding one over the other would imply a
   single shot. Both are cropped to 3:4 so the pair reads as a fair comparison. */
.ba{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:22px 0 10px}
.ba-i{position:relative;margin:0;border-radius:var(--r);overflow:hidden;background:var(--band);
  border:1px solid var(--line)}
.ba-i img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block;border-radius:0;margin:0}
.ba-tag{position:absolute;top:12px;left:12px;z-index:2;background:rgba(16,24,40,.84);color:#fff;
  font-size:12px;font-weight:700;letter-spacing:.02em;padding:5px 11px;border-radius:999px;
  backdrop-filter:saturate(140%) blur(6px)}
.ba-tag--a{background:var(--green)}
.ba-i figcaption{padding:12px 14px 14px;font-size:13.5px;line-height:1.45;color:var(--ink-70);
  text-align:left;hyphens:none}
.ba-cap{font-size:13.5px;color:var(--ink-50);margin-top:2px;text-align:left}
@media (max-width:560px){ .ba{grid-template-columns:1fr} }
/* Bigger banner picture on the screen repair page only */
.phero:has(img[src*="ykl-mac-ipad-screens"]) .wrap{grid-template-columns:1fr 1fr}
/* Keyboard page: crop the tall photo into a landscape shape */
.phero-art img[src*="ykl-bench-1-full"]{aspect-ratio:4/2.5;object-fit:cover;object-position:center 55%}
/* Section intro text: normal spacing, no word-splitting */
.sec-head p{text-align:left;hyphens:none}
/* Banner paragraph: normal word spacing, no word-splitting */
.phero p.lead{text-align:left;hyphens:none}
/* iPad page: crop the tall photo into a landscape shape */
.phero-art img[src*="ykl-ipad-bench-full"]{aspect-ratio:4/2.5;object-fit:cover;object-position:center 55%}
/* Apple Watch page: crop the tall photo into a landscape shape */
.phero-art img[src*="ykl-watch-glass"]{aspect-ratio:4/2.5;object-fit:cover;object-position:center 50%}
/* Home reviews: one divider line under the heading, big quote centred in its column */
.sec-head + .rev-grid{border-top:0}
.rev--lead{justify-content:center}
/* Reviews: three equal columns, same text size */
.rev-grid{grid-template-columns:repeat(3,1fr);border-top:0}
.rev,.rev--lead{grid-row:auto;border-right:1px solid var(--line);border-bottom:0;justify-content:flex-start}
.rev:last-child{border-right:0}
.rev p,.rev--lead p{font-size:clamp(16px,1.3vw,18px);line-height:1.55;letter-spacing:normal;flex:1}
.rev--lead .rev-who,.rev-who{margin-top:auto;padding-top:14px}
@media (max-width:900px){.rev-grid{grid-template-columns:1fr}.rev,.rev--lead{border-right:0;border-bottom:1px solid var(--line)}.rev:last-child{border-bottom:0}}
/* 5 easy steps: centre the intro text and add space above the steps */
#process .sec-head .lead{text-align:center;margin-left:auto;margin-right:auto;hyphens:none}
#process .sec-head .lead{margin-top:clamp(20px,2.2vw,32px)}
/* Devices page: space under the title, description left-aligned in 2–3 lines */
.dev-block-copy .lead{margin-top:18px;max-width:none;text-align:left;hyphens:none}
/* Water damage page: crop the tall photo into a landscape shape */
.phero-art img[src*="ykl-water-damage-full"]{aspect-ratio:5/3;object-fit:cover;object-position:center 80%}
/* "Good to know" / "What is included" lists: line up the descriptions */
.abox ul li:has(> b){display:grid;grid-template-columns:6.6em 1fr;column-gap:12px;align-items:baseline}
/* 5 easy steps: tidy on MacBook and laptop screens */
.proc-i p{text-align:left;hyphens:none;max-width:none}
@media (min-width:981px){ .proc-i b{min-height:2.6em} }
