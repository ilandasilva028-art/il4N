/* L'Onde : cheveux, halo et eau en WebGL2 maison. Sans bibliothèque. */
(function () {
  'use strict';
  var Q = new URLSearchParams(location.search), CAPTURE = Q.has('capture'), POSTER = Q.has('poster');
  var calme = matchMedia('(prefers-reduced-motion: reduce)');
  var dlg = document.querySelector('dialog');
  document.querySelector('.reserver').addEventListener('click', function (e) { if (dlg.showModal) { e.preventDefault(); dlg.showModal(); } });

  var VS_QUAD = '#version 300 es\nvoid main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}';
  var HEAD = '#version 300 es\nprecision highp float;\nuniform vec2 uRes;uniform float uT,uDpr;\n';
  var NOISE = 'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}' +
    'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}' +
    'float fbm(vec2 p){return .55*n(p)+.3*n(p*2.03+7.)+.15*n(p*4.1+3.);}\n';

  /* fond : scène 0 = nuit de lagon, scène 1 = bassin turquoise */
  var FS_BG = HEAD + NOISE + 'uniform int uScene;uniform sampler2D uTitre;uniform vec3 uRing;out vec4 o;\n' +
    'float caust(vec2 p,float t){vec2 q=p+vec2(fbm(p+t*.21),fbm(p-t*.17+9.))*1.7;float a=abs(sin(q.x*2.1+t*.5)+sin(q.y*2.3-t*.4)+sin((q.x+q.y)*1.4));return pow(max(0.,1.-a*.62),3.);}\n' +
    'void main(){vec2 p=vec2(gl_FragCoord.x,uRes.y*uDpr-gl_FragCoord.y)/uDpr,uv=p/uRes;vec3 c;\n' +
    'if(uScene==0){c=mix(vec3(.012,.19,.21),vec3(.045,.025,.11),smoothstep(0.,1.,uv.y));\n' +
    ' vec2 g=(p-uRing.xy)/max(uRes.x,uRes.y);c+=vec3(.01,.36,.36)*exp(-dot(g,g)*9.);\n' +
    ' c+=vec3(.42,.07,.16)*exp(-dot(uv-vec2(1.02,.12),uv-vec2(1.02,.12))*7.);\n' +
    ' c+=vec3(.25,.85,.8)*caust(p/70.,uT)*.10*smoothstep(.45,1.,uv.y);\n' +
    ' float v=fbm(vec2(p.x/150.+fbm(p/190.-vec2(0,uT*.06)),p.y/230.+uT*.11));c+=vec3(.45,.62,.66)*smoothstep(.5,.9,v)*.17*smoothstep(.15,.75,uv.y);\n' +
    ' vec4 tt=texture(uTitre,uv);c=mix(c,mix(vec3(1.,.95,.88),vec3(.98,.72,.62),smoothstep(.0,.34,uv.y)),tt.a);}\n' +
    'else{vec2 g=(p-uRing.xy)/uRing.z;float d=length(g);c=mix(vec3(.02,.60,.60),vec3(.01,.20,.31),smoothstep(.1,2.0,d));\n' +
    ' c+=vec3(.55,1.,.88)*caust(p/58.,uT*.8)*(.34*exp(-d*d*.35)+.07);\n' +
    ' c=mix(c,c*.62,smoothstep(1.05,1.,d)*smoothstep(.72,1.,d));c=mix(c,vec3(.02,.16,.25),smoothstep(.12,.0,uv.y)+smoothstep(.86,1.,uv.y));}\n' +
    'o=vec4(c,1);}';

  /* cheveux : un ruban par mèche, instancié, éclairage anisotrope */
  var VS_HAIR = HEAD + 'layout(location=0) in vec4 a;layout(location=1) in vec4 b;\n' +
    'uniform vec2 uP[64];uniform float uW,uAmp,uFin;uniform vec3 uTour;uniform vec4 uF[6];uniform float uFs[6];uniform float uSeg;\n' +
    'out vec3 vT;out float vS,vSide,vTone,vDepth,vRnd;\n' +
    'vec2 pos(float s,out float z){int k=int(a.x)*4;float m=1.-s;\n' +
    ' vec2 c=m*m*m*uP[k]+3.*m*m*s*uP[k+1]+3.*m*s*s*uP[k+2]+s*s*s*uP[k+3];\n' +
    ' vec2 d=3.*m*m*(uP[k+1]-uP[k])+6.*m*s*(uP[k+2]-uP[k+1])+3.*s*s*(uP[k+3]-uP[k+2]);\n' +
    ' vec2 nn=normalize(vec2(-d.y,d.x));\n' +
    ' float w=uW*(.34+.55*sin(s*2.6)+.75*s*s*s);\n' +
    ' float ph=a.x*1.9+a.y*.85+a.w*.5;float f=12.5+mod(a.x,3.)*1.7;\n' +
    ' float wav=uAmp*sin(s*f+ph-uT*.9)*smoothstep(.02,.5,s);\n' +
    ' z=cos(s*f+ph-uT*.9)*smoothstep(.02,.4,s);\n' +
    ' float fly=step(.955,b.y)*sin(s*9.+b.z*20.+uT*.7)*uW*.9*s;\n' +
    ' vec2 p=c+nn*(a.y*w+wav+fly+sin(s*31.+b.z*30.)*1.1*s)+vec2(sin(uT*.55+a.x+s*3.),0.)*9.*s*s;\n' +
    ' for(int i=0;i<6;i++){vec2 e=p-uF[i].xy;float g=exp(-dot(e,e)/(uFin*uFin));p+=(uF[i].zw*(.6+s*.7)+normalize(e+.01)*uFin*.48)*g*uFs[i]*smoothstep(0.,.2,s)*(.55+.45*b.z);}\n' +
    ' if(uTour.z>0.){float an=(.16*sin(uT*.42)+.05*sin(uT*1.1+a.x))*s;vec2 e=p-uTour.xy;p=uTour.xy+mat2(cos(an),sin(an),-sin(an),cos(an))*e;}\n' +
    ' return p;}\n' +
    'void main(){float s=float(gl_VertexID/2)/uSeg,side=float(gl_VertexID&1)*2.-1.;float L=a.z;float z,z2;\n' +
    ' vec2 p=pos(s*L,z),q=pos(s*L+.01,z2);vec2 t=normalize(q-p);\n' +
    ' float hw=b.x*(1.-smoothstep(.72,1.,s)*.9);p+=vec2(-t.y,t.x)*side*hw;\n' +
    ' vT=normalize(vec3(t,z*.55+(b.z-.5)*.16));vS=s*L;vSide=side;vTone=b.w;vDepth=a.w;vRnd=b.z;\n' +
    ' gl_Position=vec4(p.x/uRes.x*2.-1.,1.-p.y/uRes.y*2.,0,1);}';
  var FS_HAIR = '#version 300 es\nprecision highp float;in vec3 vT;in float vS,vSide,vTone,vDepth,vRnd;out vec4 o;\n' +
    'void main(){vec3 T=normalize(vT),L=normalize(vec3(-.55,-.5,.67)),H=normalize(L+vec3(0,0,1));\n' +
    ' float th=dot(T,H)+(vRnd-.5)*.22;float s1=pow(max(0.,1.-th*th),70.);float t2=dot(T,H)-.34;float s2=pow(max(0.,1.-t2*t2),16.);\n' +
    ' float dif=sqrt(max(0.,1.-pow(dot(T,L),2.)));\n' +
    ' vec3 c=mix(vec3(.13,.018,.030),vec3(.52,.11,.045),smoothstep(0.,.45,vS));c=mix(c,vec3(.93,.43,.13),smoothstep(.45,1.,vS)*(.4+.6*vTone));\n' +
    ' c=mix(c,vec3(.55,.04,.17),step(.78,vTone)*.6);\n' +
    ' c*=(.34+.72*dif);\n' +
    ' c+=vec3(1.,.82,.56)*s1*(.35+.65*vDepth)*.95+vec3(1.,.30,.22)*s2*.20*vDepth;\n' +
    ' c*=mix(.34,1.08,vDepth);c+=vec3(.0,.20,.22)*pow(abs(vSide),2.)*(1.-vDepth)*.6;\n' +
    ' float al=(1.-smoothstep(.35,1.,abs(vSide)))*.96*smoothstep(0.,.11,vS)*smoothstep(1.,.86,vS*.5+.5*vS*vS*vS);\n' +
    ' o=vec4(c*al,al);}';

  /* halo : l'arceau chromé et ses filets d'eau */
  var VS_RING = HEAD + 'uniform vec3 uRing;uniform float uRy,uTube,uFront,uBras;out float vA,vSide;\n' +
    'void main(){float k=float(gl_VertexID/2)/90.,side=float(gl_VertexID&1)*2.-1.;float a=(uFront>.5?0.:3.14159265)+k*3.14159265;\n' +
    ' vec2 p=uRing.xy+vec2(cos(a)*uRing.z,sin(a)*uRy);vec2 t=normalize(vec2(-sin(a)*uRing.z,cos(a)*uRy));\n' +
    ' float ep=.72+.28*max(0.,sin(a));\n' +
    ' if(uBras>.5){float m=1.-k;vec2 A=uRing.xy+vec2(uRing.z,0),B=A+vec2(uRing.z*.34,0),C=vec2(uRes.x+30.,uRing.y+uRy*1.1),D=vec2(uRes.x+40.,uRes.y*.86);\n' +
    '  p=m*m*m*A+3.*m*m*k*B+3.*m*k*k*C+k*k*k*D;t=normalize(3.*m*m*(B-A)+6.*m*k*(C-B)+3.*k*k*(D-C));ep=1.15;a=k*9.;}\n' +
    ' p+=vec2(-t.y,t.x)*side*uTube*ep;vA=a;vSide=side;gl_Position=vec4(p.x/uRes.x*2.-1.,1.-p.y/uRes.y*2.,0,1);}';
  var FS_RING = '#version 300 es\nprecision highp float;uniform float uT;in float vA,vSide;out vec4 o;\n' +
    'void main(){float y=vSide;vec3 c=mix(vec3(.05,.20,.24),vec3(.72,.88,.86),smoothstep(-1.,-.2,y));c=mix(c,vec3(.10,.16,.22),smoothstep(-.1,.35,y));c=mix(c,vec3(.95,.62,.45),smoothstep(.45,.95,y));\n' +
    ' c+=vec3(1.)*pow(max(0.,1.-abs(y+.45)*3.),2.)*(.55+.45*sin(vA*3.+uT*1.3));c+=vec3(.5,1.,.95)*pow(max(0.,sin(vA*2.-uT*.9)),30.)*.7;\n' +
    ' float al=smoothstep(1.,.82,abs(y));o=vec4(c*al,al);}';
  var VS_JET = HEAD + 'uniform vec3 uRing;uniform float uRy,uFront,uN,uFall,uIn,uTop;out float vS,vSide,vR;out float vF;\n' +
    'void main(){float i=float(gl_InstanceID);float r=fract(sin(i*91.7)*4375.5);float a=(i+.5*r)/uN*6.2831853;\n' +
    ' float s=float(gl_VertexID/2)/30.,side=float(gl_VertexID&1)*2.-1.;vec2 dir=vec2(cos(a),sin(a));\n' +
    ' vec2 p=uRing.xy+dir*vec2(uRing.z,uRy);vec2 q;\n' +
    ' if(uTop>.5){float l=s*uRing.z*(.20+.12*r);q=p-dir*l;}\n' +
    ' else{q=p-dir*vec2(uRing.z,uRy)*uIn*(1.-(1.-s)*(1.-s))+vec2(0,uFall*(.82+.3*r)*(.12*s+.88*s*s));}\n' +
    ' q.x+=sin(s*23.-uT*9.+r*40.)*.7*s;\n' +
    ' float w=(uTop>.5?mix(2.6,.4,s):(r>.86?7.+4.*r:.8+2.2*r)*(1.-s*.25));vec2 nn=uTop>.5?vec2(-dir.y,dir.x):vec2(1,0);q+=nn*side*w;\n' +
    ' vS=s;vSide=side;vR=r;vF=((sin(a)>0.)==(uFront>.5)||uTop>.5)?1.:0.;gl_Position=vF>.5?vec4(q.x/uRes.x*2.-1.,1.-q.y/uRes.y*2.,0,1):vec4(2,2,2,1);}';
  var FS_JET = '#version 300 es\nprecision highp float;uniform float uT;in float vS,vSide,vR,vF;out vec4 o;\n' +
    'void main(){float f=fract(vS*(2.2+vR)-uT*(1.7+vR*.6)+vR*7.);float pul=vR>.86?.5*pow(.5+.5*sin(f*6.2831),2.):pow(f,3.)*smoothstep(1.,.82,f);\n' +
    ' float gap=vR>.86?1.:mix(1.,.5+.5*sin(vS*90.-uT*26.+vR*40.),smoothstep(.55,1.,vS)*.85);\n' +
    ' float ed=smoothstep(.25,.85,abs(vSide))*(1.-smoothstep(.85,1.,abs(vSide)));\n' +
    ' float al=(.06+.26*ed+.42*pul)*gap*(1.-smoothstep(.75,1.,vS))*smoothstep(0.,.02,vS)*(vR>.86?.45*(1.-vSide*vSide):1.);\n' +
    ' o=vec4(vec3(.72,.98,.97)*al+vec3(.3)*al*pul,al*.55);}';

  /* passe finale : rides, reflet du bassin, vapeur, grain */
  var FS_POST = HEAD + NOISE + 'uniform sampler2D uImg;uniform int uScene;uniform float uWL;uniform vec3 uRing;uniform vec4 uD[20];out vec4 o;\n' +
    'vec2 ride(vec2 p,float sq){vec2 g=vec2(0);for(int i=0;i<20;i++){vec4 d=uD[i];if(d.w==0.)continue;float age=uT-d.z;if(age<0.||age>3.5)continue;\n' +
    '  vec2 e=(p-d.xy)*vec2(1,sq);float r=length(e)+.01;float fr=r-age*105.;float env=exp(-fr*fr/1500.)*exp(-age*1.25)*min(1.,r/10.)*d.w;g+=e/r*cos(fr*.19)*env;}return g;}\n' +
    'void main(){vec2 p=vec2(gl_FragCoord.x,uRes.y*uDpr-gl_FragCoord.y)/uDpr;vec2 g;vec3 c;float w=0.;\n' +
    'if(uScene==0){float below=p.y-uWL-3.*sin(p.x/60.+uT*.9);\n' +
    ' if(below>0.){w=1.;g=ride(p,3.2);vec2 m=vec2(p.x,uWL-below*1.55);m.x+=sin(below*.21-uT*2.2+p.x*.012)*(1.5+below*.06)+g.x*16.;m.y+=sin(p.x*.045+uT*1.4+below*.11)*3.+g.y*22.;\n' +
    '  vec2 u=m/uRes;c=texture(uImg,vec2(u.x,1.-u.y)).rgb*mix(.78,.34,min(1.,below/(uRes.y-uWL)));c=mix(c,vec3(.02,.13,.17),.24);\n' +
    '  c+=vec3(.6,1.,.95)*max(0.,-g.y-g.x*.4)*.55;c+=vec3(.5,.95,.92)*exp(-below*below/14.)*.20*n(vec2(p.x/60.-uT*.3,1.));c=mix(texture(uImg,vec2(p.x/uRes.x,1.-p.y/uRes.y)).rgb,c,smoothstep(0.,22.,below));\n' +
    '  c+=vec3(.55,.9,.9)*pow(max(0.,sin(below*.55-uT*1.8+n(vec2(p.x/34.,below/9.+uT*.4))*7.)),18.)*.085;}\n' +
    ' else{g=ride(p,1.);vec2 u=(p+g*3.)/uRes;c=texture(uImg,vec2(u.x,1.-u.y)).rgb;c+=vec3(.6,1.,.95)*max(0.,-g.y-g.x*.5)*.16;}\n' +
    ' float v=fbm(vec2(p.x/105.+fbm(p/130.+uT*.05)*1.4,p.y/150.+uT*.15));float zone=exp(-pow((p.y-uWL)/(uRes.y*.11),2.));c+=vec3(.62,.82,.86)*smoothstep(.42,.95,v)*zone*.30;}\n' +
    'else{vec2 wg=vec2(0);for(int i=0;i<22;i++){float a=float(i)/22.*6.2831853+.13;vec2 s=uRing.xy+vec2(cos(a),sin(a))*uRing.z*.80;vec2 e=p-s;float r=length(e)+.01;wg+=e/r*cos(r*.23-uT*5.+float(i)*1.7)*exp(-r/(uRing.z*.30))*min(1.,r/8.);}\n' +
    ' float in_=smoothstep(1.03,.97,length(p-uRing.xy)/uRing.z);wg*=.30*in_;g=ride(p,1.)*.3+wg;vec2 u=(p+g*11.)/uRes;c=texture(uImg,vec2(u.x,1.-u.y)).rgb;\n' +
    ' float l=max(0.,-g.y*.8-g.x*.6);c+=vec3(.75,1.,.95)*(l*l*.55+l*.12);c*=1.-max(0.,g.y*.6+g.x*.4)*.16;}\n' +
    'vec2 q=p/uRes-.5;c*=1.-dot(q,q)*.42;c+=(h(p+fract(uT))-.5)*.028;o=vec4(c,1);}';

  function prog(gl, vs, fs) {
    function sh(t, s) { var x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; }
    var p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    var cache = {}; return { p: p, u: function (n) { return n in cache ? cache[n] : (cache[n] = gl.getUniformLocation(p, n)); } };
  }
  function hasard(seed) { return function () { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }; }

  function Scene(sec, id) {
    var cv = sec.querySelector('canvas'), gl = cv.getContext('webgl2', { alpha: false, antialias: false, preserveDrawingBuffer: CAPTURE || POSTER, failIfMajorPerformanceCaveat: !CAPTURE && !Q.has('gpu') });
    if (!gl) return null;
    var info = gl.getExtension('WEBGL_debug_renderer_info');
    if (!CAPTURE && !Q.has('gpu') && info && /swiftshader|llvmpipe|software/i.test(gl.getParameter(info.UNMASKED_RENDERER_WEBGL))) return null; /* dessin logiciel : image fixe */
    var S = { sec: sec, visible: id === 0, drops: [], trail: [], last: null, dirty: true };
    var bg = prog(gl, VS_QUAD, FS_BG), hair = prog(gl, VS_HAIR, FS_HAIR), ring = prog(gl, VS_RING, FS_RING), jet = prog(gl, VS_JET, FS_JET), post = prog(gl, VS_QUAD, FS_POST);
    var vao = gl.createVertexArray(), vide = gl.createVertexArray(), buf = gl.createBuffer();
    var fbo = gl.createFramebuffer(), tex = gl.createTexture(), titre = gl.createTexture();
    var W, H, dpr, G, nStr, scaleDpr = 1;
    var SEG = 72;

    function setTex(t) { gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); }

    function geometrie() {
      var port = W < H * 0.9, P = [], L = [], i, k;
      if (id === 0) {
        var base = port ? [[1.20, .085], [.93, .30], [-.04, .40], [.47, .94]] : [[.80, -.08], [1.02, .34], [.46, .46], [.66, .97]];
        var sp = port ? W * .15 : W * .054;
        /* 8 mèches : écartées au milieu, réunies en haut */
        for (k = 0; k < 8; k++) {
          var o = (k - 3.5) / 3.5, r = hasard(90 + k);
          var e = [o * sp * .22, o * sp * .7 + (r() - .5) * sp * .5, o * sp * 1.25 + (r() - .5) * sp, o * sp * (port ? 2.1 : 2.4) + (r() - .5) * sp];
          for (i = 0; i < 4; i++) P.push(base[i][0] * W + e[i], base[i][1] * H + (i === 2 ? o * sp * .5 : 0) + (i === 3 ? (r() - .5) * H * .07 : 0));
        }
        var cx = (port ? .50 : .675) * W, cy = (port ? .475 : .50) * H, rx = port ? W * .405 : Math.min(W * .215, H * .40);
        G = { port: port, ring: [cx, cy, rx], ry: rx * (port ? .25 : .23), tube: port ? 8.5 : 13, wl: (port ? .755 : .79) * H, sw: port ? W * .072 : W * .030, amp: port ? W * .030 : W * .013, jets: port ? 96 : 130 };
        nStr = port ? 2300 : 3400;
      } else {
        var R = port ? Math.min(W * .43, H * .245) : Math.min(H * .385, W * .27);
        var ox = (port ? .5 : .66) * W, oy = (port ? .525 : .52) * H;
        /* les mèches entrent en haut du cercle et tournent avec l'eau */
        for (k = 0; k < 14; k++) {
          var rr = hasard(300 + k), a = -.85 + k / 13 * 5.0 + (rr() - .5) * .2, r2 = .66 + .16 * rr(), r3 = .62 + .34 * ((k * 5) % 14) / 13;
          var b = a + 1.35;
          P.push(ox + (k - 6.5) * R * .006, oy - R * 1.0,
            ox + (k - 6.5) * R * .035, oy - R * .55,
            ox + Math.cos(a) * R * r2 * 1.25, oy + Math.sin(a) * R * r2 * 1.25,
            ox + Math.cos(b) * R * r3, oy + Math.sin(b) * R * r3);
        }
        G = { port: port, ring: [ox, oy, R], ry: R, tube: port ? 8 : 12, wl: 1e5, sw: R * .072, amp: R * .034, jets: 34 };
        nStr = port ? 2200 : 3200;
      }
      var uP = new Float32Array(128); uP.set(P); G.P = uP;
      var n = id === 0 ? 8 : 14, rnd = hasard(7 + id), data = [];
      for (i = 0; i < nStr; i++) {
        k = rnd() * n | 0;
        var sub = (rnd() * 6 | 0) / 5 * 2 - 1;           /* petites mèches dans la mèche */
        var u = sub * .78 + (rnd() - .5) * .42 + (rnd() < .06 ? (rnd() - .5) * 1.6 : 0);
        var depth = Math.min(1, Math.max(0, .12 + (k % 3) * .22 + rnd() * .34 + (sub + 1) * .08));
        var len2 = .72 + .28 * Math.pow(rnd(), .5);
        var hw = (rnd() < .09 ? .5 : .85 + rnd() * .75) * (G.port ? .95 : 1.15);
        data.push([k, u, len2, depth, hw, rnd(), rnd(), Math.min(1, ((k * 37) % n) / n * .7 + rnd() * .4)]);
      }
      data.sort(function (x, y) { return x[3] - y[3]; });
      var f = new Float32Array(nStr * 8); for (i = 0; i < nStr; i++) f.set(data[i], i * 8);
      gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, f, gl.STATIC_DRAW);
      for (i = 0; i < 2; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 32, i * 16); gl.vertexAttribDivisor(i, 1); }
      gl.bindVertexArray(null);
    }

    function dessineTitre() {
      var c = document.createElement('canvas'); c.width = Math.round(W * dpr); c.height = Math.round(H * dpr);
      var h1 = sec.querySelector('h1');
      if (h1 && !POSTER) {
        var x = c.getContext('2d'), r = h1.getBoundingClientRect(), s = sec.getBoundingClientRect(), st = getComputedStyle(h1);
        x.scale(dpr, dpr); x.font = st.fontSize + ' Gloock'; x.fillStyle = '#fff'; x.textBaseline = 'middle';
        if ('letterSpacing' in x) x.letterSpacing = st.letterSpacing;
        x.fillText(h1.textContent, r.left - s.left, r.top - s.top + r.height * .53);
      }
      setTex(titre); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c);
    }

    S.taille = function () {
      W = sec.clientWidth; H = sec.clientHeight; if (!W) return;
      dpr = Math.min(devicePixelRatio || 1, W < 700 ? 1.75 : 1.5) * scaleDpr;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      setTex(tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, cv.width, cv.height, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
      gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
      geometrie(); dessineTitre(); S.dirty = true;
    };
    S.titre = function () { dessineTitre(); S.dirty = true; };
    S.reduit = function () { if (scaleDpr > .62) { scaleDpr *= .78; S.taille(); return true; } return false; };

    S.goutte = function (x, y, t, a) { S.drops.push([x, y, t, a]); if (S.drops.length > 20) S.drops.shift(); };
    S.doigt = function (x, y, t) {
      var l = S.last, vx = 0, vy = 0;
      if (l && t - l[2] < .25) { vx = x - l[0]; vy = y - l[1]; var m = Math.hypot(vx, vy), max = 70; vx *= 2.2; vy *= 2.2; if (m * 2.2 > max) { vx *= max / (m * 2.2); vy *= max / (m * 2.2); } if (m < 14 && t - l[3] < .09) return; }
      S.last = [x, y, t, t];
      S.trail.push([x, y, vx, vy, t]); if (S.trail.length > 6) S.trail.shift();
      S.goutte(x, y, t, .85);
    };

    var uF = new Float32Array(24), uFs = new Float32Array(6), uD = new Float32Array(80), nextSplash = 0, rs = hasard(11);
    S.rendu = function (t) {
      var i;
      if (id === 0 && t > nextSplash) { /* les filets frappent le bassin */
        var a = rs() * 6.283; S.goutte(G.ring[0] + Math.cos(a) * G.ring[2] * .7, G.wl + 10 + Math.max(0, Math.sin(a)) * (H - G.wl) * .42 + rs() * 8, t, .30 + rs() * .22); nextSplash = t + .28;
      }
      uF.fill(0); uFs.fill(0);
      for (i = 0; i < S.trail.length; i++) { var f = S.trail[i], age = t - f[4]; if (age < 0) continue; uF.set(f.slice(0, 4), i * 4); uFs[i] = Math.exp(-age * 2.3) * Math.cos(age * 5.5) * Math.min(1, age * 9 + .25) * .62; }
      uD.fill(0); for (i = 0; i < S.drops.length; i++) uD.set(S.drops[i], i * 4);
      function com(p) { gl.useProgram(p.p); gl.uniform2f(p.u('uRes'), W, H); gl.uniform1f(p.u('uT'), t); gl.uniform1f(p.u('uDpr'), dpr); }
      gl.viewport(0, 0, cv.width, cv.height);
      gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.disable(gl.BLEND); gl.bindVertexArray(vide);
      com(bg); gl.uniform1i(bg.u('uScene'), id); gl.uniform3fv(bg.u('uRing'), G.ring); gl.bindTexture(gl.TEXTURE_2D, titre); gl.uniform1i(bg.u('uTitre'), 0); gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      function halo(front) {
        gl.bindVertexArray(vide);
        if (id === 0 || front) {
          com(jet); gl.uniform3fv(jet.u('uRing'), G.ring); gl.uniform1f(jet.u('uRy'), G.ry); gl.uniform1f(jet.u('uFront'), front); gl.uniform1f(jet.u('uN'), G.jets); gl.uniform1f(jet.u('uTop'), id); gl.uniform1f(jet.u('uIn'), .34); gl.uniform1f(jet.u('uFall'), G.wl + (H - G.wl) * .22 - G.ring[1]);
          gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 62, G.jets);
        }
        com(ring); gl.uniform1f(ring.u('uBras'), 0); gl.uniform3fv(ring.u('uRing'), G.ring); gl.uniform1f(ring.u('uRy'), G.ry); gl.uniform1f(ring.u('uTube'), G.tube); gl.uniform1f(ring.u('uFront'), front); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 182);
        if (front && id === 0) { gl.uniform1f(ring.u('uBras'), 1); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 182); }
      }
      if (id === 0) halo(0);
      com(hair); gl.uniform2fv(hair.u('uP'), G.P); gl.uniform1f(hair.u('uW'), G.sw); gl.uniform1f(hair.u('uAmp'), G.amp); gl.uniform1f(hair.u('uFin'), G.port ? 66 : 105); gl.uniform4fv(hair.u('uF'), uF); gl.uniform1fv(hair.u('uFs'), uFs); gl.uniform1f(hair.u('uSeg'), SEG); gl.uniform3f(hair.u('uTour'), G.ring[0], G.ring[1], id);
      gl.bindVertexArray(vao); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, (SEG + 1) * 2, nStr);
      if (id === 0) halo(1); else { halo(0); halo(1); }
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.disable(gl.BLEND); gl.bindVertexArray(vide);
      com(post); gl.bindTexture(gl.TEXTURE_2D, tex); gl.uniform1i(post.u('uImg'), 0); gl.uniform1i(post.u('uScene'), id); gl.uniform1f(post.u('uWL'), G.wl); gl.uniform3fv(post.u('uRing'), G.ring); gl.uniform4fv(post.u('uD'), uD); gl.drawArrays(gl.TRIANGLES, 0, 3);
      S.dirty = false; sec.classList.add('gl');
    };
    S.geo = function () { return { W: W, H: H, G: G }; };

    function pt(e) { var r = sec.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    ['pointermove', 'pointerdown'].forEach(function (n) {
      sec.addEventListener(n, function (e) { if (calme.matches || pause) return; var p = pt(e); S.touche = performance.now(); S.doigt(p[0], p[1], horloge); }, { passive: true });
    });
    /* au doigt, pointermove s'arrête quand la page défile : touchmove continue */
    sec.addEventListener('touchmove', function (e) { if (calme.matches || pause) return; var p = pt(e.touches[0]); S.touche = performance.now(); S.doigt(p[0], p[1], horloge); }, { passive: true });
    cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); sec.classList.remove('gl'); S.mort = true; });
    return S;
  }

  var scenes = [], horloge = 3.0, pause = false, avant = 0, raf = 0, lent = 0;
  try { document.querySelectorAll('[data-scene]').forEach(function (s, i) { var x = Scene(s, i); if (x) scenes.push(x); }); } catch (e) { console.error(e); return; }
  if (!scenes.length) return;

  function fantome(S, t, maintenant) { /* sans doigt, une main invisible passe de temps en temps */
    if (maintenant - (S.touche || 0) < 4000) return;
    var c = t % 7.5; if (c < 4.6 || c > 5.9) return;
    var k = (c - 4.6) / 1.3, g = S.geo(), e = k * k * (3 - 2 * k);
    S.doigt(g.G.ring[0] + g.G.ring[2] * (.75 - 1.4 * e), g.G.ring[1] - g.H * .10 + g.H * .08 * e, t);
  }
  function boucle(now) {
    raf = 0; var dt = avant ? Math.min(.05, (now - avant) / 1000) : .016;
    if (avant && now - avant > 40) lent++; else if (lent) lent--;
    avant = now; horloge += dt;
    var actif = false;
    scenes.forEach(function (S) { if (!S.visible || S.mort) return; actif = true; fantome(S, horloge, now); S.rendu(horloge); if (lent > 40) { if (!S.reduit()) bp.click(); lent = 0; } /* appareil trop lent : on fige l'eau */ });
    if (actif && !pause && !calme.matches && !document.hidden) raf = requestAnimationFrame(boucle); else avant = 0;
  }
  function relance() { if (CAPTURE) return; if (calme.matches || pause) { scenes.forEach(function (S) { if (S.visible && S.dirty) S.rendu(horloge); }); return; } if (!raf) raf = requestAnimationFrame(boucle); }

  var bp = document.querySelector('.pause');
  bp.hidden = calme.matches;
  bp.addEventListener('click', function () { pause = !pause; bp.setAttribute('aria-pressed', pause); bp.setAttribute('aria-label', pause ? 'Relancer l’eau' : 'Arrêter l’eau'); relance(); });

  document.fonts.load('100px Gloock').then(function () { return document.fonts.ready; }).then(function () {
    scenes.forEach(function (S) { S.taille(); });
    var larg = innerWidth, haut = innerHeight, tm;
    addEventListener('resize', function () { clearTimeout(tm); tm = setTimeout(function () { if (innerWidth === larg && Math.abs(innerHeight - haut) < 120) return; larg = innerWidth; haut = innerHeight; scenes.forEach(function (S) { S.taille(); }); relance(); }, 180); });
    calme.addEventListener('change', relance);
    document.addEventListener('visibilitychange', relance);
    new IntersectionObserver(function (es) { es.forEach(function (e) { scenes.forEach(function (S) { if (S.sec === e.target) { S.visible = e.isIntersecting; S.dirty = true; } }); }); relance(); }).observe(scenes[0].sec);
    if (scenes[1]) new IntersectionObserver(function (es) { scenes[1].visible = es[es.length - 1].isIntersecting; scenes[1].dirty = true; relance(); }).observe(scenes[1].sec);
    if (CAPTURE) {
      /* images à heure fixe, pour les captures et la vidéo */
      window.__rendu = function (i, t, doigt) { var S = scenes[i]; horloge = t; if (doigt) S.doigt(doigt[0], doigt[1], t); S.rendu(t); };
      window.__pret = true;
    } else {
      /* un premier mouvement avant que l'image s'affiche */
      scenes[0].rendu(horloge); relance();
    }
  });
})();
