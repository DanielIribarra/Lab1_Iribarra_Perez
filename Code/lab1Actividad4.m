clear
clc
% Actividad 4

% Matriz y evaluacion de lambda en la matriz caracteristica (A - lambda*I)
A = [0 2;
     1 1];
eig(A) % lambda_1 = 2, lambda_2 = -1
M_minus1 = A + eye(2);
M_2 = A - 2*eye(2);
% Calcular los espacios propios asociados a cada valor propio
rref(M_2);
rref(M_minus1);

% Calcular matrices de cambio de base
I_alpha_to_c2 = [1 -2;
                 1 1];
det_I_alpha_to_c2 = det(I_alpha_to_c2);
I_c2_to_alpha = (I_alpha_to_c2^-1); % det_I_alpha_to_c2* para verlo bien

% Comprobacion
B = I_alpha_to_c2*diag([2 -1])*I_c2_to_alpha
