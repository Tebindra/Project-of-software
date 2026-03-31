<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Library — Recover Password</title>
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400&family=Lora:ital,wght@0,400;0,500;1,400&family=Petit+Formal+Script&display=swap" rel="stylesheet"/>
  <!-- <p>Go to the <a href="front page.html">login page</a> to recover your password.</p> -->
  <style>
  /* ================================================================
     VARIABLES
  ================================================================ */
  :root {
    --wd:   #3d1f0a;   /* wood dark   */
    --wm:   #6b3a1f;   /* wood mid    */
    --wl:   #a0622a;   /* wood light  */
    --wg:   #c4874a;   /* wood grain  */
    --we:   #2a1206;   /* wood edge   */
    --page: #fdf8ef;
    --ps:   #e8d9b8;   /* page shadow */
    --ink:  #2c1a0e;
    --inkl: #6b4c32;
    --gold: #c9a132;
    --golg: #f0c844;
    --ok:   #0d3320;
    --okb:  #4caf50;
    --er:   #4a1010;
    --erb:  #cc3333;
    --t: .3s ease;
  }
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  html,body{height:100%;font-family:'Lora',Georgia,serif;overflow-x:hidden}

  /* ── Background ─────────────────────────────────────────────── */
  body{
    min-height:100vh; display:flex; flex-direction:column;
    align-items:center; justify-content:center; padding:24px 16px 40px;
    background:
      url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.75' numOctaves='4' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='0.04'/%3E%3C/svg%3E"),
      linear-gradient(180deg,#f7ead0 0%,#e9cf96 55%,#c4944a 100%);
  }
  body::before{
    content:''; position:fixed; top:-120px; left:50%; transform:translateX(-50%);
    width:700px; height:500px;
    background:radial-gradient(ellipse at center,rgba(255,210,100,.28) 0%,transparent 70%);
    pointer-events:none; z-index:0;
  }

  /* ── Header ─────────────────────────────────────────────────── */
  .lib-header{position:relative;z-index:10;text-align:center;margin-bottom:26px;animation:fadeD .7s ease both}
  .lib-header .crest{font-size:2.2rem;display:block;margin-bottom:6px;filter:drop-shadow(0 2px 8px rgba(100,50,0,.3))}
  .lib-header h1{font-family:'Playfair Display',serif;font-size:clamp(1.4rem,4vw,2.2rem);font-weight:900;color:var(--wd);letter-spacing:.04em;text-shadow:0 2px 8px rgba(200,140,40,.25)}
  .lib-header .sub{font-family:'Petit Formal Script',cursive;font-size:clamp(.8rem,2vw,1rem);color:var(--wl);margin-top:4px;letter-spacing:.06em}
  .lib-header .div{margin:10px auto 0;width:120px;height:2px;background:linear-gradient(90deg,transparent,var(--gold),transparent)}
  @keyframes fadeD{from{opacity:0;transform:translateY(-18px)}to{opacity:1;transform:translateY(0)}}

  /* ── Bookcase ────────────────────────────────────────────────── */
  .bookcase{
    position:relative; z-index:5; width:min(700px,96vw);
    background:
      repeating-linear-gradient(90deg,rgba(0,0,0,.06) 0,rgba(0,0,0,0) 3px,rgba(255,180,80,.04) 3px,rgba(255,180,80,0) 8px),
      linear-gradient(160deg,var(--wg) 0%,var(--wm) 40%,var(--wd) 100%);
    border-radius:6px 6px 4px 4px; padding:18px 18px 0;
    box-shadow:0 30px 80px rgba(30,10,0,.55),0 4px 12px rgba(0,0,0,.4),
      inset 0 0 0 2px rgba(255,200,100,.1),inset 3px 0 8px rgba(0,0,0,.25),inset -3px 0 8px rgba(0,0,0,.25);
    animation:cabIn .8s cubic-bezier(.4,0,.2,1) .1s both;
  }
  @keyframes cabIn{from{opacity:0;transform:translateY(30px) scale(.97)}to{opacity:1;transform:translateY(0) scale(1)}}
  .bookcase::before{content:'';position:absolute;top:0;left:0;right:0;height:14px;background:linear-gradient(180deg,var(--wg),var(--wm));border-radius:6px 6px 0 0;border-bottom:2px solid var(--we)}

  /* ── Shelf ───────────────────────────────────────────────────── */
  .shelf-row{position:relative;padding-top:12px}
  .shelf-plank{position:relative;z-index:3;height:18px;margin:0 -4px;
    background:repeating-linear-gradient(90deg,rgba(0,0,0,.07) 0,rgba(0,0,0,0) 4px,rgba(255,200,80,.06) 4px,rgba(255,200,80,0) 9px),
    linear-gradient(180deg,var(--wg) 0%,#8b4d1e 50%,var(--wd) 100%);
    border-top:2px solid var(--wg);border-bottom:3px solid var(--we);
    box-shadow:0 6px 16px rgba(0,0,0,.45),0 2px 4px rgba(0,0,0,.3),inset 0 1px 0 rgba(255,220,120,.25);border-radius:1px}
  .shelf-contents{display:flex;align-items:flex-end;gap:3px;padding:0 8px;min-height:200px;position:relative;z-index:2}

  /* ── Deco books ──────────────────────────────────────────────── */
  .book{flex-shrink:0;border-radius:2px 3px 3px 2px;position:relative;cursor:default;
    transition:transform var(--t),filter var(--t);
    box-shadow:-2px 0 4px rgba(0,0,0,.35),2px 0 6px rgba(0,0,0,.2),inset -3px 0 6px rgba(0,0,0,.2),inset 2px 0 4px rgba(255,255,255,.08);
    transform-origin:bottom center}
  .book:hover{transform:translateY(-10px) rotate(-1deg);filter:brightness(1.12)}
  .book::after{content:'';position:absolute;inset:0;
    background:repeating-linear-gradient(180deg,transparent 0,transparent 14px,rgba(0,0,0,.06) 14px,rgba(0,0,0,.06) 15px);border-radius:inherit}
  .book .st{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
    writing-mode:vertical-rl;text-orientation:mixed;transform:rotate(180deg);
    font-family:'Playfair Display',serif;font-size:9px;font-weight:700;color:rgba(255,255,255,.7);
    letter-spacing:.12em;text-transform:uppercase;overflow:hidden;padding:6px 2px;
    text-shadow:0 1px 2px rgba(0,0,0,.4);pointer-events:none}
  .book .band{position:absolute;left:0;right:0;height:5px;background:linear-gradient(90deg,var(--gold),var(--golg),var(--gold));opacity:.7}

  /* ── Open-book form container ────────────────────────────────── */
  .obw{flex:0 0 auto;position:relative;z-index:10;margin:0 6px;animation:bookOpen .6s cubic-bezier(.4,0,.2,1) .5s both}
  @keyframes bookOpen{from{opacity:0;transform:scaleX(.1) translateY(20px)}to{opacity:1;transform:scaleX(1) translateY(0)}}
  .ob{display:flex;width:clamp(310px,54vw,430px);min-height:240px;position:relative;filter:drop-shadow(0 10px 30px rgba(40,15,0,.5))}
  .pl,.pr{flex:1;background:var(--page);position:relative;display:flex;flex-direction:column;justify-content:center;padding:20px 18px 16px}
  .pl{border-radius:4px 0 0 4px;border-right:1px solid var(--ps);background:linear-gradient(to right,#e8d8b5 0%,var(--page) 15%);box-shadow:inset -4px 0 12px rgba(100,60,0,.12)}
  .pl::before{content:'';position:absolute;inset:14px 14px 14px 28px;pointer-events:none;background:repeating-linear-gradient(180deg,transparent 0,transparent 23px,rgba(180,150,100,.25) 23px,rgba(180,150,100,.25) 24px)}
  .pr{border-radius:0 4px 4px 0;background:linear-gradient(to left,#e8d8b5 0%,var(--page) 15%);box-shadow:inset 4px 0 12px rgba(100,60,0,.12)}
  .pr::before{content:'';position:absolute;inset:14px 28px 14px 14px;pointer-events:none;background:repeating-linear-gradient(180deg,transparent 0,transparent 23px,rgba(180,150,100,.25) 23px,rgba(180,150,100,.25) 24px)}
  .crease{width:16px;flex-shrink:0;background:linear-gradient(90deg,#c4a070,#e8c88a 30%,#f0d090 50%,#e0b870 70%,#b89050);box-shadow:inset 2px 0 4px rgba(0,0,0,.2),inset -2px 0 4px rgba(0,0,0,.2)}

  /* Left-page branding */
  .brand{text-align:center;position:relative;z-index:1;padding:8px 0}
  .brand .bi{font-size:2.2rem;display:block;margin-bottom:8px;filter:sepia(.3)}
  .brand h2{font-family:'Playfair Display',serif;font-size:clamp(.95rem,2.4vw,1.2rem);font-weight:700;color:var(--wd);line-height:1.2;margin-bottom:4px}
  .brand .ed{font-style:italic;font-size:.68rem;color:var(--inkl);letter-spacing:.05em}
  .brand .gr{margin:10px auto 0;width:55px;height:1px;background:linear-gradient(90deg,transparent,var(--gold),transparent)}
  .brand .ch{margin-top:10px;font-size:.58rem;color:var(--wl);letter-spacing:.18em;text-transform:uppercase}
  .brand::before,.brand::after{content:'✦';font-size:9px;color:var(--gold);position:absolute;top:0}
  .brand::before{left:0}.brand::after{right:0}

  /* ── Steps (shown one at a time) ─────────────────────────────── */
  .step{position:relative;z-index:1;display:none;flex-direction:column;gap:10px}
  .step.active{display:flex;animation:stepIn .35s ease both}
  @keyframes stepIn{from{opacity:0;transform:translateX(10px)}to{opacity:1;transform:translateX(0)}}

  .ph{font-family:'Playfair Display',serif;font-size:.82rem;font-weight:700;color:var(--wd);
    letter-spacing:.08em;text-transform:uppercase;margin-bottom:2px;display:flex;align-items:center;gap:6px}
  .ph::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,var(--ps),transparent)}

  .step p.desc{font-size:.66rem;color:var(--inkl);font-style:italic;line-height:1.5;margin-bottom:2px}

  /* Fields */
  .if{display:flex;flex-direction:column;gap:3px}
  .if label{font-size:.58rem;font-weight:500;color:var(--inkl);letter-spacing:.14em;text-transform:uppercase;padding-left:2px;display:flex;align-items:center;gap:5px}
  .if label .li{font-size:10px}
  .if .iw{position:relative}
  .if input{width:100%;padding:8px 32px 8px 10px;background:rgba(255,255,255,.5);border:none;
    border-bottom:2px solid var(--ps);border-radius:2px 2px 0 0;
    font-family:'Lora',serif;font-size:.76rem;color:var(--ink);outline:none;transition:all var(--t);caret-color:var(--gold)}
  .if input::placeholder{font-style:italic;color:#c0a880;font-size:.7rem}
  .if input:focus{background:rgba(255,248,230,.9);border-bottom-color:var(--wm);box-shadow:0 2px 0 var(--gold)}
  .if.err input{border-bottom-color:#b33;box-shadow:0 2px 0 #e05}
  .eye{position:absolute;right:8px;top:50%;transform:translateY(-50%);font-size:12px;cursor:pointer;color:#c0a880;transition:color var(--t);user-select:none}
  .eye:hover{color:var(--wm)}

  /* Strength bar */
  .str-wrap{display:flex;gap:3px;margin-top:3px}
  .str-bar{flex:1;height:3px;border-radius:2px;background:#e0d0b8;transition:background .3s}
  .str-bar.w{background:#cc3333}.str-bar.m{background:var(--gold)}.str-bar.s{background:#4caf50}
  .str-label{font-size:.56rem;color:var(--inkl);margin-top:1px;font-style:italic;text-align:right}

  /* Buttons */
  .btn{position:relative;width:100%;padding:9px 0;background:var(--wd);color:var(--golg);
    border:1px solid var(--gold);border-radius:2px;font-family:'Playfair Display',serif;
    font-size:.8rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;cursor:pointer;
    transition:all var(--t);overflow:hidden}
  .btn:hover{background:var(--wm);box-shadow:0 4px 16px rgba(60,20,0,.4);transform:translateY(-1px)}
  .btn:active{transform:scale(.98)}.btn:disabled{opacity:.6;cursor:not-allowed;transform:none}
  .btn .spin{display:inline-block;width:11px;height:11px;border:2px solid rgba(255,255,255,.3);
    border-top-color:var(--golg);border-radius:50%;animation:sp .7s linear infinite;vertical-align:middle;margin-right:5px}
  @keyframes sp{to{transform:rotate(360deg)}}

  /* Back link */
  .back-row{text-align:center;font-size:.6rem;color:var(--inkl);font-style:italic}
  .back-row a{color:var(--wm);font-weight:500;text-decoration:none;transition:color var(--t)}
  .back-row a:hover{color:var(--wd);text-decoration:underline}

  /* Token display box */
  .token-box{background:rgba(255,248,220,.7);border:1px dashed var(--gold);border-radius:3px;
    padding:8px 10px;font-size:.65rem;font-family:monospace;color:var(--wd);word-break:break-all;
    line-height:1.6;position:relative}
  .token-box .token-label{font-size:.55rem;color:var(--inkl);font-family:'Lora',serif;font-style:italic;display:block;margin-bottom:3px}
  .copy-btn{position:absolute;top:6px;right:6px;background:var(--gold);border:none;border-radius:2px;
    padding:2px 7px;font-size:.55rem;cursor:pointer;font-family:'Lora',serif;color:var(--wd);
    transition:all var(--t)}
  .copy-btn:hover{background:var(--golg)}

  /* Timer badge */
  .timer-badge{display:inline-flex;align-items:center;gap:5px;font-size:.62rem;color:var(--inkl);
    font-style:italic;background:rgba(200,160,80,.15);border:1px solid rgba(200,160,80,.3);
    border-radius:20px;padding:3px 10px}
  .timer-badge .td{font-weight:600;color:var(--wm);font-style:normal;min-width:28px;text-align:center}
  .timer-badge.exp .td{color:#b33}

  /* Cabinet base */
  .cab-base{height:22px;margin:0 -18px;background:linear-gradient(180deg,var(--wm),var(--wd));
    border-radius:0 0 6px 6px;border-top:3px solid var(--we);box-shadow:0 8px 24px rgba(0,0,0,.5);position:relative}
  .cab-base::before,.cab-base::after{content:'';position:absolute;bottom:-8px;width:30px;height:8px;
    background:var(--we);border-radius:0 0 3px 3px}
  .cab-base::before{left:40px}.cab-base::after{right:40px}

  /* lower shelf */
  .shelf-row-2 .shelf-contents{min-height:75px;gap:2px;padding:0 6px}
  .bkend{flex-shrink:0;width:14px;background:linear-gradient(180deg,#888,#555);border-radius:1px;box-shadow:2px 0 4px rgba(0,0,0,.4)}
  .bkend.l{border-radius:2px 1px 1px 2px}.bkend.r{border-radius:1px 2px 2px 1px}

  /* ── Toast ───────────────────────────────────────────────────── */
  .toast{position:fixed;top:24px;left:50%;transform:translateX(-50%) translateY(-80px);
    background:var(--wd);color:var(--golg);padding:11px 26px;border-radius:3px;border:1px solid var(--gold);
    font-family:'Lora',serif;font-size:.8rem;font-style:italic;letter-spacing:.03em;
    box-shadow:0 8px 32px rgba(0,0,0,.4);z-index:1000;opacity:0;
    transition:all .4s cubic-bezier(.4,0,.2,1);white-space:nowrap;
    display:flex;align-items:center;gap:10px;pointer-events:none}
  .toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
  .toast.e{background:var(--er);border-color:var(--erb);color:#ffaaaa}
  .toast.s{background:var(--ok);border-color:var(--okb);color:#a8f0b0}

  /* API status */
  .api-dot{position:fixed;bottom:14px;right:14px;z-index:100;
    font-family:'Lora',serif;font-size:.62rem;font-style:italic;padding:4px 12px;border-radius:20px;
    border:1px solid rgba(200,160,80,.35);background:rgba(60,30,10,.75);color:rgba(240,200,100,.8);
    backdrop-filter:blur(6px);display:flex;align-items:center;gap:6px}
  .api-dot .d{width:7px;height:7px;border-radius:50%;flex-shrink:0}
  .api-dot.on  .d{background:#4caf50;box-shadow:0 0 6px #4caf50}
  .api-dot.off .d{background:#cc3333;box-shadow:0 0 6px #cc3333}
  .api-dot.chk .d{background:var(--gold);animation:pulse 1s ease-in-out infinite}
  @keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}

  /* Footer */
  .lib-footer{position:relative;z-index:5;margin-top:20px;font-style:italic;font-size:.7rem;
    color:rgba(60,30,0,.5);letter-spacing:.06em;text-align:center}

  /* Responsive */
  @media(max-width:540px){
    .ob{width:290px}.pl,.crease{display:none}.pr{border-radius:4px}
    .shelf-contents{gap:2px}.bookcase{padding:14px 10px 0}
  }
  </style>
</head>
<body>

  <!-- ── Header ────────────────────────────────────────────────── -->
  <header class="lib-header">
    <span class="crest">🏛️</span>
    <h1>My Library System</h1>
    <p class="sub">Password Recovery Desk</p>
    <div class="div"></div>
  </header>

  <!-- ── Bookcase ──────────────────────────────────────────────── -->
  <main class="bookcase">

    <!-- TOP SHELF -->
    <section class="shelf-row shelf-row-1">
      <div class="shelf-contents">

        <!-- Deco books LEFT -->
        <div class="book" style="width:20px;height:150px;background:#8B2252"><span class="st">Historia</span><span class="band" style="top:16px"></span></div>
        <div class="book" style="width:26px;height:165px;background:#1a4a6b"><span class="st">Codex</span></div>
        <div class="book" style="width:17px;height:135px;background:#2d5a27"><span class="st">Flora</span></div>
        <div class="book" style="width:30px;height:172px;background:#7a4f1e"><span class="st">Encyclopaedia</span><span class="band" style="top:10px"></span></div>
        <div class="book" style="width:18px;height:142px;background:#4b2d6e"><span class="st">Mythos</span></div>

        <!-- ── OPEN BOOK  ─────────────────────────────────────── -->
        <div class="obw" id="openBook">
          <div class="ob">

            <!-- Left branding page -->
            <div class="pl">
              <div class="brand">
                <span class="bi">📖</span>
                <h2>Recovery<br/>Desk</h2>
                <p class="ed">Librarian's Edition</p>
                <div class="gr"></div>
                <p class="ch" id="chapterTag">Chapter · Reset</p>
              </div>
            </div>

            <div class="crease"></div>

            <!-- Right form page -->
            <div class="pr">

              <!-- ── STEP 1: Enter email ──────────────────────── -->
              <div class="step active" id="step1">
                <h3 class="ph">Recover Access</h3>
                <p class="desc">Enter your registered email and we'll generate a secure reset token.</p>

                <div class="if" id="fe1">
                  <label><span class="li">✉</span> Email Address</label>
                  <div class="iw">
                    <input id="inpEmail" type="email" placeholder="your@email.com" autocomplete="email"/>
                  </div>
                </div>

                <button class="btn" id="btnRequest" type="button">Send Reset Token</button>
                <p class="back-row"><a href="index.html" id="backLogin">← Back to Sign In</a></p>
              </div>

              <!-- ── STEP 2: Token issued ─────────────────────── -->
              <div class="step" id="step2">
                <h3 class="ph">Token Issued</h3>
                <p class="desc">Copy the token below (check your console / server log for the full link).</p>

                <div class="token-box" id="tokenBox">
                  <span class="token-label">Reset Token</span>
                  <span id="tokenDisplay">—</span>
                  <button class="copy-btn" id="copyBtn">Copy</button>
                </div>

                <div class="timer-badge" id="timerBadge">
                  ⏳ Expires in <span class="td" id="timerDisplay">15:00</span>
                </div>

                <button class="btn" id="btnGoReset" type="button">Enter New Password →</button>
                <p class="back-row"><a href="#" id="resendLink">Resend token</a></p>
              </div>

              <!-- ── STEP 3: New password ─────────────────────── -->
              <div class="step" id="step3">
                <h3 class="ph">New Password</h3>

                <div class="if" id="fe3tok">
                  <label><span class="li">🔖</span> Reset Token</label>
                  <div class="iw">
                    <input id="inpToken" type="text" placeholder="Paste token here"/>
                  </div>
                </div>

                <div class="if" id="fe3pw">
                  <label><span class="li">🔑</span> New Password</label>
                  <div class="iw">
                    <input id="inpNewPw" type="password" placeholder="Min 6 characters"/>
                    <span class="eye" id="eyeNew" title="Show/Hide">👁</span>
                  </div>
                  <div class="str-wrap" id="strBars">
                    <div class="str-bar" id="sb1"></div>
                    <div class="str-bar" id="sb2"></div>
                    <div class="str-bar" id="sb3"></div>
                    <div class="str-bar" id="sb4"></div>
                  </div>
                  <div class="str-label" id="strLabel"></div>
                </div>

                <div class="if" id="fe3con">
                  <label><span class="li">✔</span> Confirm Password</label>
                  <div class="iw">
                    <input id="inpConf" type="password" placeholder="Repeat password"/>
                    <span class="eye" id="eyeConf" title="Show/Hide">👁</span>
                  </div>
                </div>

                <button class="btn" id="btnReset" type="button">Reset Password</button>
                <p class="back-row"><a href="#" id="backStep2">← Back</a></p>
              </div>

              <!-- ── STEP 4: Success ──────────────────────────── -->
              <div class="step" id="step4">
                <div style="text-align:center;padding:16px 0">
                  <div style="font-size:2.4rem;margin-bottom:10px">🎉</div>
                  <h3 class="ph" style="justify-content:center;margin-bottom:8px">Password Reset!</h3>
                  <p class="desc" style="text-align:center">Your password has been updated. You may now sign in with your new credentials.</p>
                </div>
                <button class="btn" id="btnSignIn" type="button">← Sign In</button>
              </div>

            </div><!-- /pr -->
          </div><!-- /ob -->
        </div><!-- /obw -->

        <!-- Deco books RIGHT -->
        <div class="book" style="width:22px;height:155px;background:#c0392b"><span class="st">Annales</span><span class="band" style="top:14px"></span></div>
        <div class="book" style="width:28px;height:168px;background:#1c5c5c"><span class="st">Navigatio</span></div>
        <div class="book" style="width:17px;height:138px;background:#5a3e1b"><span class="st">Botanica</span></div>
        <div class="book" style="width:24px;height:158px;background:#2c3e50"><span class="st">Philosophia</span></div>
        <div class="book" style="width:19px;height:145px;background:#7d6608"><span class="st">Alchimia</span></div>

      </div>
      <div class="shelf-plank"></div>
    </section>

    <!-- LOWER DECO SHELF -->
    <section class="shelf-row shelf-row-2">
      <div class="shelf-contents">
        <div class="bkend l" style="height:72px"></div>
        <div class="book" style="width:22px;height:72px;background:#6e2a35"><span class="st">Poetica</span></div>
        <div class="book" style="width:16px;height:65px;background:#183d3d"><span class="st">Aqua</span></div>
        <div class="book" style="width:20px;height:69px;background:#2d5a27"><span class="st">Silva</span></div>
        <div class="book" style="width:28px;height:75px;background:#7a4f1e"><span class="st">Geographia</span><span class="band" style="top:8px"></span></div>
        <div class="book" style="width:18px;height:62px;background:#8B2252"><span class="st">Astrum</span></div>
        <div class="book" style="width:14px;height:67px;background:#c0392b"><span class="st">Artes</span></div>
        <div class="book" style="width:26px;height:74px;background:#1a4a6b"><span class="st">Lexicon</span></div>
        <div class="book" style="width:22px;height:70px;background:#4b2d6e"><span class="st">Musica</span></div>
        <div class="book" style="width:17px;height:64px;background:#1c5c5c"><span class="st">Mare</span></div>
        <div class="book" style="width:30px;height:78px;background:#2c3e50"><span class="st">Theologia</span><span class="band" style="bottom:8px"></span></div>
        <div class="book" style="width:20px;height:68px;background:#7d6608"><span class="st">Fauna</span></div>
        <div class="book" style="width:16px;height:63px;background:#5a3e1b"><span class="st">Terra</span></div>
        <div class="book" style="width:23px;height:71px;background:#8B2252"><span class="st">Cosmos</span></div>
        <div class="book" style="width:18px;height:66px;background:#c0392b"><span class="st">Lingua</span></div>
        <div class="book" style="width:27px;height:76px;background:#2d5a27"><span class="st">Historia</span></div>
        <div class="bkend r" style="height:72px"></div>
      </div>
      <div class="shelf-plank"></div>
    </section>

    <div class="cab-base"></div>
  </main>

  <footer class="lib-footer">Knowledge is the key to every door &nbsp;·&nbsp; All rights reserved</footer>

  <!-- API status dot -->
  <div class="api-dot chk" id="apiDot">
    <span class="d"></span><span id="apiTxt">Checking server…</span>
  </div>

  <!-- Toast -->
  <div class="toast" id="toast"><span id="tIcon"></span><span id="tText"></span></div>


  <script>
  /* ================================================================
     CONFIG
  ================================================================ */
  const API = "http://localhost:5000";

  /* ================================================================
     ELEMENTS
  ================================================================ */
  const steps      = ["step1","step2","step3","step4"].map(id => document.getElementById(id));
  const btnRequest = document.getElementById("btnRequest");
  const btnGoReset = document.getElementById("btnGoReset");
  const btnReset   = document.getElementById("btnReset");
  const btnSignIn  = document.getElementById("btnSignIn");
  const inpEmail   = document.getElementById("inpEmail");
  const inpToken   = document.getElementById("inpToken");
  const inpNewPw   = document.getElementById("inpNewPw");
  const inpConf    = document.getElementById("inpConf");
  const tokenDisp  = document.getElementById("tokenDisplay");
  const timerBadge = document.getElementById("timerBadge");
  const timerDisp  = document.getElementById("timerDisplay");
  const copyBtn    = document.getElementById("copyBtn");
  const resendLink = document.getElementById("resendLink");
  const backStep2  = document.getElementById("backStep2");
  const chapterTag = document.getElementById("chapterTag");
  const apiDot     = document.getElementById("apiDot");
  const apiTxt     = document.getElementById("apiTxt");
  const eyeNew     = document.getElementById("eyeNew");
  const eyeConf    = document.getElementById("eyeConf");

  /* Field wrappers */
  const fe1   = document.getElementById("fe1");
  const fe3t  = document.getElementById("fe3tok");
  const fe3p  = document.getElementById("fe3pw");
  const fe3c  = document.getElementById("fe3con");

  /* ================================================================
     STATE
  ================================================================ */
  let currentToken   = "";
  let tokenExpiresAt = null;
  let timerInterval  = null;

  /* ================================================================
     TOAST
  ================================================================ */
  let _tt;
  function toast(msg, type="i") {
    const t = document.getElementById("toast");
    t.className = "toast";
    document.getElementById("tIcon").textContent = type==="e" ? "✘" : type==="s" ? "✔" : "ℹ";
    if(type==="e") t.classList.add("e");
    if(type==="s") t.classList.add("s");
    document.getElementById("tText").textContent = msg;
    t.classList.add("show");
    clearTimeout(_tt);
    _tt = setTimeout(() => t.classList.remove("show"), 3600);
  }

  /* ================================================================
     STEP NAVIGATION
  ================================================================ */
  const chapters = ["I · Request", "II · Token", "III · Reset", "IV · Done"];
  function goStep(n) {
    steps.forEach((s,i) => s.classList.toggle("active", i===n));
    chapterTag.textContent = "Chapter · " + chapters[n];
    // wobble book
    const ob = document.getElementById("openBook");
    ob.style.animation="none"; void ob.offsetWidth; ob.style.animation="bookOpen .4s ease both";
  }

  /* ================================================================
     SERVER HEALTH
  ================================================================ */
  async function checkHealth() {
    try {
      const r = await fetch(`${API}/`, {signal:AbortSignal.timeout(4000)});
      if(r.ok){ apiDot.className="api-dot on"; apiTxt.textContent="Server online"; }
      else throw 0;
    } catch { apiDot.className="api-dot off"; apiTxt.textContent="Server offline"; }
  }
  checkHealth();

  /* ================================================================
     FIELD HELPERS
  ================================================================ */
  function mark(el, state) { el.classList.toggle("err", state==="err"); }
  const validEmail = v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim());

  /* ================================================================
     STEP 1 — Request token
  ================================================================ */
  btnRequest.addEventListener("click", async () => {
    const email = inpEmail.value.trim().toLowerCase();
    if(!email || !validEmail(email)) { mark(fe1,"err"); toast("Enter a valid email.", "e"); return; }
    mark(fe1,"");

    btnRequest.disabled = true;
    btnRequest.innerHTML = '<span class="spin"></span> Searching records…';

    try {
      const res  = await fetch(`${API}/forgot-password`, {
        method:"POST", headers:{"Content-Type":"application/json"},
        body: JSON.stringify({email})
      });
      const data = await res.json();

      if(res.ok) {
        // Extract token from response for demo (in production only server logs it)
        // Here we ask the user to check the server console; we also
        // expose it in the UI for the dev demo via a separate verify ping.
        toast(data.message || "Reset link generated. Check server console.", "s");
        // Pre-fill token input if we get it (dev helper)
        const link = data.reset_link || "";
        const m    = link.match(/token=([a-f0-9]{32})/i);
        if(m) { currentToken = m[1]; tokenDisp.textContent = currentToken; inpToken.value = currentToken; }
        else  { tokenDisp.textContent = "(check server console for token)"; }

        // Start 15-min countdown
        tokenExpiresAt = Date.now() + 15*60*1000;
        startTimer();
        goStep(1);
      } else {
        toast(data.message || "Request failed.", "e");
      }
    } catch {
      toast("Cannot reach server. Is Flask running?", "e");
      apiDot.className="api-dot off"; apiTxt.textContent="Server offline";
    } finally {
      btnRequest.disabled = false;
      btnRequest.textContent = "Send Reset Token";
    }
  });

  inpEmail.addEventListener("focus", () => mark(fe1,""));
  inpEmail.addEventListener("keydown", e => { if(e.key==="Enter") btnRequest.click(); });

  /* ================================================================
     STEP 2 — Timer + copy
  ================================================================ */
  function startTimer() {
    clearInterval(timerInterval);
    timerInterval = setInterval(() => {
      const left = Math.max(0, tokenExpiresAt - Date.now());
      const m    = String(Math.floor(left/60000)).padStart(2,"0");
      const s    = String(Math.floor((left%60000)/1000)).padStart(2,"0");
      timerDisp.textContent = `${m}:${s}`;
      if(left === 0) {
        clearInterval(timerInterval);
        timerBadge.classList.add("exp");
        timerDisp.textContent = "Expired";
        toast("Token has expired. Please request a new one.", "e");
      }
    }, 1000);
  }

  copyBtn.addEventListener("click", () => {
    navigator.clipboard?.writeText(currentToken).then(() => {
      copyBtn.textContent = "Copied!";
      setTimeout(() => copyBtn.textContent = "Copy", 1800);
    });
  });

  btnGoReset.addEventListener("click", () => {
    if(currentToken) inpToken.value = currentToken;
    goStep(2);
  });

  resendLink.addEventListener("click", e => { e.preventDefault(); goStep(0); });

  /* ================================================================
     STEP 3 — New password
  ================================================================ */
  backStep2.addEventListener("click", e => { e.preventDefault(); goStep(1); });

  // Show/hide toggles
  function toggleEye(inp, btn) {
    const h = inp.type==="password";
    inp.type = h ? "text" : "password";
    btn.textContent = h ? "🙈" : "👁";
  }
  eyeNew.addEventListener("click",  () => toggleEye(inpNewPw, eyeNew));
  eyeConf.addEventListener("click", () => toggleEye(inpConf,  eyeConf));

  // Password strength meter
  inpNewPw.addEventListener("input", () => {
    const v   = inpNewPw.value;
    const bars = [document.getElementById("sb1"),document.getElementById("sb2"),
                  document.getElementById("sb3"),document.getElementById("sb4")];
    const lbl = document.getElementById("strLabel");
    let score = 0;
    if(v.length >= 6)            score++;
    if(v.length >= 10)           score++;
    if(/[A-Z]/.test(v) && /[a-z]/.test(v)) score++;
    if(/[^A-Za-z0-9]/.test(v))  score++;
    const cls   = score<=1?"w":score<=2?"m":"s";
    const labels = ["","Weak","Fair","Strong","Very strong"];
    bars.forEach((b,i) => { b.className="str-bar"; if(i<score) b.classList.add(cls); });
    lbl.textContent = v.length ? (labels[score]||"") : "";
  });

  // Clear errors on focus
  [inpToken,inpNewPw,inpConf].forEach(el => el.addEventListener("focus", () => {
    mark(fe3t,""); mark(fe3p,""); mark(fe3c,"");
  }));

  btnReset.addEventListener("click", async () => {
    const token   = inpToken.value.trim();
    const newPw   = inpNewPw.value.trim();
    const confirm = inpConf.value.trim();
    let ok = true;

    if(!token)           { mark(fe3t,"err"); ok=false; }
    if(!newPw||newPw.length<6) { mark(fe3p,"err"); ok=false; }
    if(newPw !== confirm)      { mark(fe3c,"err"); toast("Passwords do not match.", "e"); ok=false; }
    if(!ok) { if(ok===false&&newPw===confirm) toast("Please fill all fields correctly.", "e"); return; }

    btnReset.disabled = true;
    btnReset.innerHTML = '<span class="spin"></span> Updating records…';

    try {
      const res  = await fetch(`${API}/reset-password`, {
        method:"POST", headers:{"Content-Type":"application/json"},
        body: JSON.stringify({token, new_password: newPw})
      });
      const data = await res.json();

      if(res.ok && data.status==="success") {
        clearInterval(timerInterval);
        toast("Password reset successfully! 📚", "s");
        goStep(3);
      } else {
        toast(data.message || "Reset failed.", "e");
        mark(fe3t,"err");
      }
    } catch {
      toast("Cannot reach server.", "e");
    } finally {
      btnReset.disabled = false;
      btnReset.textContent = "Reset Password";
    }
  });

  /* ================================================================
     STEP 4 — Sign in redirect
  ================================================================ */
  btnSignIn.addEventListener("click", () => {
    // Redirect to login page (adjust path as needed)
    window.location.href = "index.html";
  });

  /* ================================================================
     WOBBLE KEYFRAME
  ================================================================ */
  const sty = document.createElement("style");
  sty.textContent=`@keyframes wobble{0%,100%{transform:translateX(0)}20%{transform:translateX(-7px)}40%{transform:translateX(7px)}60%{transform:translateX(-4px)}80%{transform:translateX(4px)}}`;
  document.head.appendChild(sty);
  </script>

</body>
</html>