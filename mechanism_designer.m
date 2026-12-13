function mechanism_designer()
% Slider-crank (xy plane, slider on y) + slotted rocker (yz plane) designer.
% Leave unknown dimensions as NaN. Any consistent length unit.

%% ===================== USER INPUTS =====================
in.r  = 15;    % crank radius
in.L  = NaN;   % connecting rod length (pin to pin)
in.w  = 10;   % rod width (= end dia)
in.d  = NaN;   % y-distance, slider pin 1 -> pin 2 (signed)
in.H  = NaN;   % z of pin 2 centre
in.ys = 40;   % shaft centre y
in.zs = NaN;   % shaft centre z

opt.phiMax    = 47;    % rocker half-range from z-axis (deg)
opt.center    = 0;     % crank swing centre (deg): 0 = full extension
opt.alpha     = NaN;   % crank half-swing (deg). NaN = auto
opt.margin    = 0.95;  % auto swing = margin * (rod-contact limit)
opt.lam0      = 2.55;  % default L/r  (used if L unknown)
opt.mu0       = 0.54;  % default w/r  (used if w unknown)
opt.shaftDia  = NaN;   % shaft dia = slot width. NaN -> 0.4*w
opt.d0        = NaN;   % default d if nothing fixes it. NaN -> r
opt.H0        = NaN;   % default H if nothing fixes it. NaN -> 2*w
opt.rhoMinReq = NaN;   % required min distance pin2 -> shaft centre. NaN = no constraint
%% =======================================================

D = solveDesign(in,opt);
T = reportLines(D);
fprintf('%s\n',T{:});
animateDesign(D,T);
end

% ------------------------------------------------------------------
function D = solveDesign(in,opt)
tp = tand(opt.phiMax);

% h = zs - H can be fixed by (H and zs) or by the min pin2-shaft distance
hKnown = ~isnan(in.H) && ~isnan(in.zs);
hFixed = hKnown;
if hKnown
    hG = in.zs - in.H;
    if hG <= 0, error('Shaft must be above pin 2 (zs > H).'); end
elseif ~isnan(opt.rhoMinReq) && isnan(opt.alpha)
    if opt.rhoMinReq <= 0, error('opt.rhoMinReq must be > 0.'); end
    hG = opt.rhoMinReq; hFixed = true;      % min distance == h in the symmetric design
end
src = struct(); notes = {};

% ---- crank radius
if ~isnan(in.r)
    r = in.r; src.r = 'GIVEN';
elseif hFixed
    target = 2*hG*tp;
    f  = @(rr) autoStroke(rr,in,opt) - target;
    lo = 1e-3*hG; hi = 50*target;
    if ~isnan(in.L), hi = min(hi,0.999*in.L); end
    if f(lo)*f(hi) > 0
        error('No crank radius r gives the required rocker stroke with the given L/w.');
    end
    r = fzero(f,[lo hi]); src.r = 'DERIVED';
elseif ~isnan(in.L), r = in.L/opt.lam0; src.r = 'DEFAULT (L/r)';
elseif ~isnan(in.w), r = in.w/opt.mu0;  src.r = 'DEFAULT (w/r)';
else, error('Give r, or L, or w, or (H and zs), or opt.rhoMinReq.');
end

S = swingData(r,in,opt);
if ~S.ok
    error(['Rods interfere at the swing centre, or L<=r. Increase L/r or reduce w ' ...
           '(or change opt.center).']);
end
L = S.L; w = S.w;
src.L = tern(~isnan(in.L),'GIVEN','DEFAULT (L/r)');
src.w = tern(~isnan(in.w),'GIVEN','DEFAULT (w/r)');

% ---- crank half-swing
if ~isnan(opt.alpha)
    alpha = deg2rad(opt.alpha); src.alpha = 'GIVEN';
    if alpha > S.thlim, notes{end+1} = 'WARNING: swing exceeds rod-contact limit!'; end
elseif hFixed && ~isnan(in.r)
    target = 2*hG*tp;
    if S.stroke(S.thlim) < target
        error(['Rocker +-%g deg not reachable: max slider stroke before rods touch is %.3f, ' ...
               'need %.3f. Reduce h (=zs-H or rhoMinReq) or increase r.'], ...
               opt.phiMax,S.stroke(S.thlim),target);
    end
    alpha = fzero(@(a) S.stroke(a)-target,[1e-6 S.thlim]); src.alpha = 'DERIVED (from h)';
    if alpha > opt.margin*S.thlim
        notes{end+1} = 'NOTE: swing is within the safety margin of rod contact.';
    end
else
    alpha = opt.margin*S.thlim; src.alpha = 'DERIVED (margin*limit)';
end
[ds,smid] = S.stroke(alpha);

% ---- h, H, zs
if hFixed, h = hG;
else,      h = ds/(2*tp);
end
if hKnown,              H = in.H; zs = in.zs; src.H='GIVEN'; src.zs='GIVEN';
elseif ~isnan(in.H),    H = in.H; zs = H+h;   src.H='GIVEN'; src.zs='DERIVED';
elseif ~isnan(in.zs),   zs = in.zs; H = zs-h; src.zs='GIVEN'; src.H='DERIVED';
else
    H = opt.H0; if isnan(H), H = 2*w; end
    zs = H+h; src.H='DEFAULT'; src.zs='DERIVED';
end

% ---- d, ys
if ~isnan(in.d) && ~isnan(in.ys)
    d = in.d; ys = in.ys; src.d='GIVEN'; src.ys='GIVEN';
    if abs(ys-(smid+d)) > 1e-6*max(1,r)
        notes{end+1} = sprintf(['NOTE: d and ys both given -> rocker not symmetric. ' ...
                                'Symmetric would need ys = %.3f'],smid+d);
    end
elseif ~isnan(in.d), d = in.d; ys = smid+d; src.d='GIVEN'; src.ys='DERIVED';
elseif ~isnan(in.ys), ys = in.ys; d = ys-smid; src.ys='GIVEN'; src.d='DERIVED';
else
    d = opt.d0; if isnan(d), d = r; end
    ys = smid+d; src.d='DEFAULT'; src.ys='DERIVED';
end

sd = opt.shaftDia; src.sd = 'GIVEN';
if isnan(sd), sd = 0.4*w; src.sd = 'DEFAULT (0.4w)'; end

% ---- achieved rocker / slot data
D = struct('r',r,'L',L,'w',w,'d',d,'H',H,'ys',ys,'zs',zs,'h',h,'sd',sd, ...
           'c',S.c,'alpha',alpha,'thlim',S.thlim,'ds',ds,'smid',smid, ...
           'src',src,'notes',{notes},'phiMax',opt.phiMax);
th = linspace(S.c-alpha,S.c+alpha,2001);
[~,~,phi,rho] = kin(th,D);
D.phiMin = rad2deg(min(phi)); D.phiMaxAct = rad2deg(max(phi));
D.rhoMin = min(rho); D.rhoMax = max(rho);
D.Llink  = D.rhoMax + w/2;                 % link tip (centre of end radius)
D.rhoMinReq = opt.rhoMinReq;

if D.rhoMin - sd/2 < w/2
    D.notes{end+1} = 'WARNING: slot start is too close to pivot (increase h or reduce w/shaft dia).';
end
if ~isnan(opt.rhoMinReq) && D.rhoMin < opt.rhoMinReq - 1e-6*max(1,r)
    D.notes{end+1} = sprintf(['WARNING: min pin2-shaft distance %.3f < required %.3f ' ...
        '(H/zs given, or opt.alpha fixed, override it).'],D.rhoMin,opt.rhoMinReq);
end
if abs(D.phiMin+opt.phiMax)>0.05 || abs(D.phiMaxAct-opt.phiMax)>0.05
    D.notes{end+1} = sprintf('NOTE: achieved rocker = [%.2f, %.2f] deg, not +-%g.', ...
                              D.phiMin,D.phiMaxAct,opt.phiMax);
end
end

% ------------------------------------------------------------------
function ds = autoStroke(rr,in,opt)
S = swingData(rr,in,opt);
if ~S.ok, ds = 0; return; end
if isnan(opt.alpha), a = opt.margin*S.thlim; else, a = min(deg2rad(opt.alpha),S.thlim); end
ds = S.stroke(a);
end

function S = swingData(r,in,opt)
S.ok = false; S.thlim = NaN;
L = in.L; if isnan(L), L = opt.lam0*r; end
w = in.w; if isnan(w), w = opt.mu0*r;  end
S.L = L; S.w = w; S.c = deg2rad(opt.center);
c = S.c;
S.stroke = @(a) strokeOf(a,c,r,L);
if L <= r, return; end
x = deg2rad(0:0.25:180);
g = arrayfun(@(t) gapFun(c+t,r,L,w),x);
if g(1) <= 0, return; end
i = find(g<=0,1);
if isempty(i), S.thlim = pi;
else, S.thlim = fzero(@(t) gapFun(c+t,r,L,w),[x(i-1) x(i)]);
end
S.ok = true;
end

function [ds,smid] = strokeOf(a,c,r,L)
th = linspace(c-a,c+a,1501);
s  = r*cos(th)+sqrt(L^2-(r*sin(th)).^2);
ds = max(s)-min(s); smid = (max(s)+min(s))/2;
end

function [s,By,phi,rho] = kin(t,D)
s   = D.r*cos(t)+sqrt(D.L^2-(D.r*sin(t)).^2);
By  = s + D.d;
phi = atan2(By-D.ys,D.h);          % CCW from +z in the y-z view
rho = hypot(By-D.ys,D.h);          % pin 2 -> shaft distance along slot
end

function out = tern(c,a,b), if c, out=a; else, out=b; end, end

% ------------------------------------------------------------------
function T = reportLines(D)
f = @(n,v,s) sprintf('%-36s %10.3f   %s',n,v,s);
reqStr = tern(isnan(D.rhoMinReq),'',sprintf('(required >= %.3f)',D.rhoMinReq));
T = {
 '================ DESIGN RESULT ================'
 f('Crank radius r',D.r,D.src.r)
 f('Rod length L (pin-pin)',D.L,D.src.L)
 f('Rod width = end dia w',D.w,D.src.w)
 f('d: pin1 -> pin2 along y',D.d,D.src.d)
 f('H: pin2 height (z)',D.H,D.src.H)
 f('Shaft y (ys)',D.ys,D.src.ys)
 f('Shaft z (zs)',D.zs,D.src.zs)
 f('h = zs - H',D.h,'')
 f('Shaft dia = slot width',D.sd,D.src.sd)
 f('Rod-contact limit from centre (deg)',rad2deg(D.thlim),'')
 f('Crank swing +- about centre (deg)',rad2deg(D.alpha),D.src.alpha)
 f('Slider stroke (pin 2 travel)',D.ds,'')
 f('Rocker min angle (deg)',D.phiMin,'')
 f('Rocker max angle (deg)',D.phiMaxAct,'')
 f('Min pin2-shaft dist (slot start)',D.rhoMin,reqStr)
 f('Max pin2-shaft dist (slot end)',D.rhoMax,'')
 f('Slot length (centre-to-centre)',D.rhoMax-D.rhoMin,'')
 f('Link length pin2 -> tip centre',D.Llink,'(tip radius w/2)')
 };
T = [T; D.notes(:)];
end

% ------------------------------------------------------------------
function animateDesign(D,T)
r=D.r; L=D.L; w=D.w; c=D.c; a=D.alpha; H=D.H; ys=D.ys; zs=D.zs;
fig = figure('Color','w','Name','Mechanism designer','Position',[60 40 1250 780]);

% ---- sweep
N  = 700;
th = c + a*sin(linspace(0,4*pi,N));
[sS,By,phi,~] = kin(th,D);
tipY = By - D.Llink*sin(phi); tipZ = H + D.Llink*cos(phi);

% ---- (1) top view
ax1 = subplot(2,2,1); hold(ax1,'on'); axis(ax1,'equal'); grid(ax1,'on');
lim = r+L+w; axis(ax1,[-lim lim -lim lim]); xlabel(ax1,'x'); ylabel(ax1,'y');
plot(ax1,[-lim lim],[0 0],'--','Color',[.65 .65 .65]);
plot(ax1,[0 0],[-lim lim],'--','Color',[.65 .65 .65]);
hR=gobjects(4,1); hC=hR; hS=hR;
for k=1:4
    if k==2, fc=[.2 .5 .9]; fa=.75; else, fc=[.7 .7 .7]; fa=.3; end
    hR(k)=patch(ax1,nan,nan,fc,'FaceAlpha',fa,'EdgeColor','k');
    hC(k)=plot(ax1,nan,nan,'k-','LineWidth',2);
    hS(k)=plot(ax1,nan,nan,'ks','MarkerFaceColor',fc,'MarkerSize',8);
end
tt = linspace(c-a,c+a,100);
plot(ax1,1.15*r*(-sin(tt)),1.15*r*cos(tt),'g-','LineWidth',3);       % used swing
for t = [c-D.thlim c+D.thlim]                                         % contact limits
    plot(ax1,[0 1.3*r*(-sin(t))],[0 1.3*r*cos(t)],'r--','LineWidth',1.2);
end
title(ax1,'Top view (x-y):  green = swing, red = rod-contact limits');

% ---- (2) side view
ax2 = subplot(2,2,2); hold(ax2,'on'); grid(ax2,'on'); axis(ax2,'equal');
allY=[By tipY ys sS 0]; allZ=[0 H tipZ zs];
xlim(ax2,[min(allY)-w max(allY)+w]); ylim(ax2,[min(allZ)-w max(allZ)+w]);
xlabel(ax2,'y'); ylabel(ax2,'z');
plot(ax2,xlim(ax2),[0 0],'-','Color',[.5 .5 .5],'LineWidth',1);        % slider axis
plot(ax2,[ys ys],ylim(ax2),'-.','Color',[.7 .7 .7]);                   % phi = 0 line
hSl  = patch(ax2,nan,nan,[.8 .8 .8],'EdgeColor','k');
hBr  = plot(ax2,nan,nan,'k-','LineWidth',3);
hLk  = patch(ax2,nan,nan,[.95 .75 .3],'FaceAlpha',.85,'EdgeColor','k');
hSlt = patch(ax2,nan,nan,'w','EdgeColor',[.3 .3 .3]);
q = linspace(0,2*pi,40);
patch(ax2,ys+D.sd/2*cos(q),zs+D.sd/2*sin(q),[.8 .2 .2],'EdgeColor','k');
hP1 = plot(ax2,nan,nan,'ko','MarkerFaceColor','w','MarkerSize',7);
hP2 = plot(ax2,nan,nan,'ko','MarkerFaceColor','k','MarkerSize',7);
ttl2 = title(ax2,'');

% ---- (3) rocker angle vs crank angle
ax3 = subplot(2,2,3); hold(ax3,'on'); grid(ax3,'on');
thp = linspace(c-a,c+a,400); [~,~,php,~] = kin(thp,D);
plot(ax3,rad2deg(thp),rad2deg(php),'b-','LineWidth',1.5);
yline(ax3,D.phiMax,'r--'); yline(ax3,-D.phiMax,'r--');
hM = plot(ax3,nan,nan,'ro','MarkerFaceColor','r');
xlabel(ax3,'crank angle \theta (deg)'); ylabel(ax3,'rocker \phi (deg from z, CCW)');
title(ax3,'Rocker vs crank angle');

% ---- (4) text
ax4 = subplot(2,2,4); axis(ax4,'off');
text(ax4,0,1,strjoin(T,newline),'FontName','Courier New','FontSize',8, ...
     'VerticalAlignment','top','Interpreter','none');

% ---- animate
for i = 1:N
    if ~isvalid(fig), return; end
    t = th(i);
    [P,S] = geom(t,r,L);
    for kk=1:4
        [X,Y] = capsule(S(kk,:),P(kk,:),w/2);
        set(hR(kk),'XData',X,'YData',Y);
        set(hC(kk),'XData',[0 P(kk,1)],'YData',[0 P(kk,2)]);
        set(hS(kk),'XData',S(kk,1),'YData',S(kk,2));
    end
    s = sS(i); B = [By(i) H]; u = [-sin(phi(i)) cos(phi(i))];
    set(hSl,'XData',s+[-1 1 1 -1]*w/2,'YData',[-1 -1 1 1]*w/2);
    set(hBr,'XData',[s s B(1)],'YData',[0 H H]);
    set(hP1,'XData',s,'YData',0); set(hP2,'XData',B(1),'YData',B(2));
    [X,Y] = capsule(B,B+D.Llink*u,w/2);                  set(hLk,'XData',X,'YData',Y);
    [X,Y] = capsule(B+D.rhoMin*u,B+D.rhoMax*u,D.sd/2);   set(hSlt,'XData',X,'YData',Y);
    set(hM,'XData',rad2deg(t),'YData',rad2deg(phi(i)));
    set(ttl2,'String',sprintf('Side view (y-z):  \\theta=%.1f^\\circ   \\phi=%.1f^\\circ',rad2deg(t),rad2deg(phi(i))));
    drawnow limitrate; pause(0.01);
end
end

% ================= geometry helpers (same as contact code) =================
function [P,S] = geom(theta,r,L)
s = r*cos(theta)+sqrt(L^2-(r*sin(theta))^2);
P = zeros(4,2); S = zeros(4,2);
for k=0:3
    a = k*pi/2;
    P(k+1,:) = r*[cos(theta+a) sin(theta+a)];   % k=1 -> slider on +y
    S(k+1,:) = s*[cos(a) sin(a)];
end
end

function g = gapFun(theta,r,L,w)
[P,S] = geom(theta,r,L); d = inf;
for i=1:3
    for j=i+1:4
        d = min(d,segDist(S(i,:),P(i,:),S(j,:),P(j,:)));
    end
end
g = d-w;
end

function d = segDist(a1,a2,b1,b2)
if segIntersect(a1,a2,b1,b2), d = 0; return; end
d = min([ptSeg(a1,b1,b2),ptSeg(a2,b1,b2),ptSeg(b1,a1,a2),ptSeg(b2,a1,a2)]);
end

function d = ptSeg(p,a,b)
ab=b-a; t=max(0,min(1,dot(p-a,ab)/dot(ab,ab))); d=norm(p-(a+t*ab));
end

function tf = segIntersect(p1,p2,q1,q2)
cr=@(u,v) u(1)*v(2)-u(2)*v(1);
d1=cr(q2-q1,p1-q1); d2=cr(q2-q1,p2-q1); d3=cr(p2-p1,q1-p1); d4=cr(p2-p1,q2-p1);
tf=(d1*d2<0)&&(d3*d4<0);
end

function [X,Y] = capsule(A,B,R)
d=atan2(B(2)-A(2),B(1)-A(1));
t1=linspace(d-pi/2,d+pi/2,30); t2=linspace(d+pi/2,d+3*pi/2,30);
X=[B(1)+R*cos(t1),A(1)+R*cos(t2)]; Y=[B(2)+R*sin(t1),A(2)+R*sin(t2)];
end
