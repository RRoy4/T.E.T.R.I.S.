function crank_rod_contact()
% Four 90-deg-spaced slider-cranks: find crank angle(s) where connecting
% rods touch, and animate.

    % ---------- user inputs ----------
    ans_ = inputdlg({'Crank radius r','Connecting rod length L (pin to pin)', ...
                     'Rod width w (= end dia)'}, 'Inputs', 1, {'1','2.55','0.54'});
    if isempty(ans_), return; end
    r = str2double(ans_{1}); L = str2double(ans_{2}); w = str2double(ans_{3});
    assert(L > r, 'Need L > r');

    % ---------- find touching angles ----------
    th  = deg2rad(0:0.05:360);
    g   = arrayfun(@(t) gapFun(t,r,L,w), th);
    idx = find(sign(g(1:end-1)).*sign(g(2:end)) <= 0 & ~(g(1:end-1)==0 & g(2:end)==0));
    roots_deg = [];
    for i = idx
        try
            t0 = fzero(@(t) gapFun(t,r,L,w), [th(i) th(i+1)]);
            roots_deg(end+1) = mod(rad2deg(t0),360); %#ok<AGROW>
        catch
        end
    end
    roots_deg = unique(round(roots_deg,4));
    if isempty(roots_deg)
        fprintf('No touching angle found for these inputs.\n');
    else
        fprintf('Rods touch at crank angle theta (deg) = %s\n', mat2str(roots_deg,6));
        fprintf('(theta measured from each crank''s own slider axis; 0 = full extension)\n');
        fprintf('gap<0 between consecutive roots => rods interfere.\n');
    end

    % ---------- animation ----------
    fig = figure('Color','w','Name','Slider-crank rods'); ax = axes(fig); hold(ax,'on');
    axis(ax,'equal'); lim = (r+L+w); axis(ax,[-lim lim -lim lim]); grid(ax,'on');
    cols = lines(4);
    hR = gobjects(4,1); hC = gobjects(4,1); hS = gobjects(4,1);
    for k = 1:4
        hR(k) = patch(ax,nan,nan,cols(k,:),'FaceAlpha',0.7,'EdgeColor','k');
        hC(k) = plot(ax,nan,nan,'k-','LineWidth',2);
        hS(k) = plot(ax,nan,nan,'ks','MarkerFaceColor',cols(k,:),'MarkerSize',10);
    end
    plot(ax,0,0,'k+','MarkerSize',12);
    plot(ax,r*cos(linspace(0,2*pi,200)),r*sin(linspace(0,2*pi,200)),'k:');
    for k = 0:3                                  % slider axes
        a = k*pi/2; plot(ax,lim*[-cos(a) cos(a)],lim*[-sin(a) sin(a)],'--','Color',[.6 .6 .6]);
    end
    ttl = title(ax,'');

    % sweep, pausing at each touching angle
    sweep = deg2rad(0:1:360);
    stops = deg2rad(roots_deg);
    for t = sweep
        draw(t);
        if any(abs(t - stops) < deg2rad(0.5)), pause(1); end
        pause(0.02);
    end
    for t0 = stops                               % show each exact contact pose
        draw(t0); pause(1.5);
    end

    % ---------- nested helpers ----------
    function draw(t)
        [P,S] = geom(t,r,L);
        gp = gapFun(t,r,L,w);
        for kk = 1:4
            [X,Y] = capsule(S(kk,:),P(kk,:),w/2);
            set(hR(kk),'XData',X,'YData',Y);
            set(hC(kk),'XData',[0 P(kk,1)],'YData',[0 P(kk,2)]);
            set(hS(kk),'XData',S(kk,1),'YData',S(kk,2));
        end
        if gp < -1e-9, c = 'r'; s = 'INTERFERENCE';
        elseif abs(gp) < 1e-3, c = [0 .6 0]; s = 'TOUCHING';
        else, c = 'k'; s = 'clear'; end
        set(ttl,'String',sprintf('\\theta = %.1f°   gap = %.4f   %s',rad2deg(t),gp,s),'Color',c);
        drawnow;
    end
end

% ================= functions =================
function [P,S] = geom(theta,r,L)
% P: crank pins, S: slider pins (rows k=0..3)
    s = r*cos(theta) + sqrt(L^2 - (r*sin(theta))^2);
    P = zeros(4,2); S = zeros(4,2);
    for k = 0:3
        a = k*pi/2;
        P(k+1,:) = r*[cos(theta+a) sin(theta+a)];
        S(k+1,:) = s*[cos(a) sin(a)];
    end
end

function g = gapFun(theta,r,L,w)
% min clearance between any two rods (stadium shapes of equal width w)
    [P,S] = geom(theta,r,L);
    d = inf;
    for i = 1:3
        for j = i+1:4
            d = min(d, segDist(S(i,:),P(i,:),S(j,:),P(j,:)));
        end
    end
    g = d - w;
end

function d = segDist(a1,a2,b1,b2)
    if segIntersect(a1,a2,b1,b2), d = 0; return; end
    d = min([ptSeg(a1,b1,b2), ptSeg(a2,b1,b2), ptSeg(b1,a1,a2), ptSeg(b2,a1,a2)]);
end

function d = ptSeg(p,a,b)
    ab = b-a; t = max(0,min(1,dot(p-a,ab)/dot(ab,ab)));
    d = norm(p-(a+t*ab));
end

function tf = segIntersect(p1,p2,q1,q2)
    cr = @(u,v) u(1)*v(2)-u(2)*v(1);
    d1 = cr(q2-q1,p1-q1); d2 = cr(q2-q1,p2-q1);
    d3 = cr(p2-p1,q1-p1); d4 = cr(p2-p1,q2-p1);
    tf = (d1*d2 < 0) && (d3*d4 < 0);
end

function [X,Y] = capsule(A,B,R)
% outline of a rod with round ends, centered on segment A-B
    d = atan2(B(2)-A(2),B(1)-A(1));
    t1 = linspace(d-pi/2,d+pi/2,30); t2 = linspace(d+pi/2,d+3*pi/2,30);
    X = [B(1)+R*cos(t1), A(1)+R*cos(t2)];
    Y = [B(2)+R*sin(t1), A(2)+R*sin(t2)];
end