function StagnationPointFlow()
% Hiemenz stagnation-point boundary layer
% f''' + f*f'' - (f')^2 + 1 = 0
% Bisection shooting with classical fourth-order Runge-Kutta.

eta_max = 6.0;
N = 1000;
h = eta_max/N;
eta = linspace(0, eta_max, N+1);
tol = 1e-6;
s_low = 0.0;
s_high = 2.0;
max_iter = 100;
history = zeros(max_iter, 3);

for iter = 1:max_iter
    s = 0.5*(s_low+s_high);
    terminal_velocity = shoot(s,h,N);
    history(iter,:) = [iter,s,terminal_velocity];
    fprintf('Iteration %2d: f''''(0)=%.10f, f''(6)=%.10f\n', iter,s,terminal_velocity);
    if abs(terminal_velocity-1.0) < tol
        break;
    elseif terminal_velocity < 1.0
        s_low = s;
    else
        s_high = s;
    end
end

Y = zeros(3,N+1);
Y(:,1) = [0;0;s];
for i = 1:N
    Y(:,i+1) = rk4_step(Y(:,i),h);
end

fprintf('\nConverged wall shear f''''(0) = %.10f\n',s);
fprintf('Terminal velocity f''(6) = %.10f\n',Y(2,end));

figure('Color','w');
plot(eta,Y(1,:),'LineWidth',2); hold on;
plot(eta,Y(2,:),'LineWidth',2);
plot(eta,Y(3,:),'--','LineWidth',2);
grid on; xlabel('\eta'); ylabel('Function values');
title('Stagnation-point similarity solution');
legend('f(\eta)','f''(\eta)','f''''(\eta)','Location','best');

figure('Color','w');
plot(Y(2,:),eta,'LineWidth',2);
grid on; xlabel('f''(\eta)'); ylabel('\eta');
title('Dimensionless velocity profile');

figure('Color','w');
semilogy(history(1:iter,1),abs(history(1:iter,3)-1),'o-');
grid on; xlabel('Bisection iteration');
ylabel('|f''(6)-1|'); title('Shooting residual');
end

function Ynext = rk4_step(Y,h)
k1 = rhs(Y); k2 = rhs(Y+0.5*h*k1);
k3 = rhs(Y+0.5*h*k2); k4 = rhs(Y+h*k3);
Ynext = Y+(h/6)*(k1+2*k2+2*k3+k4);
end

function dY = rhs(Y)
f=Y(1); fp=Y(2); fpp=Y(3);
dY=[fp; fpp; fp^2-f*fpp-1];
end

function terminal_velocity = shoot(s,h,N)
Y=[0;0;s];
for j=1:N
    Y=rk4_step(Y,h);
    if any(~isfinite(Y))
        terminal_velocity=Inf;
        return;
    end
end
terminal_velocity=Y(2);
end
