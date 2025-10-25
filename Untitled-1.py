import streamlit as st
import math

st.title("🔧 Projekt MSL-30")

# Dane wejściowe
L = 25  # [mm]
a = 100
b = 100
F = 85  # [N]
F1 = 10  # [N]
F2 = 30  # [N]
typ = "J"

# Wyświetlenie danych w małych boxach
col1, col2, col3, col4 = st.columns(4)
col1.metric("L [mm]", L)
col2.metric("a [mm]", a)
col3.metric("b [mm]", b)
col4.metric("Typ", typ)

col5, col6, col7 = st.columns(3)
col5.metric("F [N]", F)
col6.metric("F1 [N]", F1)
col7.metric("F2 [N]", F2)

# Styl tła i tekstu
style_box = """
background-color: #f7f9fa;
color: #222222;
padding: 10px;
border-radius: 5px;
min-width: 300px;
display: flex;
align-items: center;
justify-content: center;
"""

def show_row(latex_formula, latex_substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(latex_formula)
    with col2:
        st.latex(latex_substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Obliczenia i wzory
Smax = a - 0.5 * L
show_row(
    r"S_{max} = a - 0.5 \cdot L",
    fr"S_{{max}} = {a} - 0.5 \cdot {L} = {Smax:.2f} \mathrm{{mm}}"
)

t = 4.0
e = 3.0
nw = (Smax - 2 * e) / t + 1
nw_zaokr = round(nw)
show_row(
    r"n_w = \frac{S_{max} - 2 e}{t} + 1",
    fr"n_w = \frac{{{Smax:.2f} - 2 \cdot {e}}}{{{t}}} + 1 = {nw:.3f} \to {nw_zaokr}"
)

mu_obl = st.slider("μ_obl", min_value=0.020, max_value=0.030, step=0.001, value=0.03, format="%.3f")

st.markdown('<div style="font-size:12px; color:gray; margin-bottom:5px;">Obliczamy siłę tarcia T1</div>', unsafe_allow_html=True)
st.markdown(f'<div style="{style_box} display:inline-block;">μ = {mu_obl:.3f}</div>', unsafe_allow_html=True)
st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

T1 = mu_obl * F
show_row(
    r"T_1 = \mu_{obl} \cdot F",
    fr"T_1 = {mu_obl:.3f} \cdot {F} = {T1:.2f} \mathrm{{N}}"
)

k = st.slider("Wybierz wartość k", min_value=0.4, max_value=0.5, step=0.01, value=0.50)
use_default_alpha = st.checkbox("Chcesz ustawić alfa = 55 stopni?", value=True)
if use_default_alpha:
    alpha_deg = 55
else:
    alpha_deg = st.slider("Wybierz kąt alfa [°]", 45, 60, 50)
alpha_rad = math.radians(alpha_deg)

Fn2 = F / math.tan(alpha_rad)
Fs2 = F / math.sin(alpha_rad)
show_row(
    r"F_{n2} = \frac{F}{\tan \alpha}",
    fr"F_{{n2}} = \frac{{{F}}}{{\tan {alpha_deg}^\circ}} = {Fn2:.2f} \mathrm{{N}}"
)
show_row(
    r"F_{s2} = \frac{F}{\sin \alpha}",
    fr"F_{{s2}} = \frac{{{F}}}{{\sin {alpha_deg}^\circ}} = {Fs2:.2f} \mathrm{{N}}"
)

Fw = k * F
Fnw = Fw / math.tan(alpha_rad)
Fsw = Fw / math.sin(alpha_rad)
show_row(
    r"F_w = k \cdot F",
    fr"F_w = {k:.2f} \cdot {F} = {Fw:.2f} \mathrm{{N}}"
)
show_row(
    r"F_{nw} = \frac{F_w}{\tan \alpha}",
    fr"F_{{nw}} = \frac{{{Fw:.2f}}}{{\tan {alpha_deg}^\circ}} = {Fnw:.2f} \mathrm{{N}}"
)
show_row(
    r"F_{sw} = \frac{F_w}{\sin \alpha}",
    fr"F_{{sw}} = \frac{{{Fw:.2f}}}{{\sin {alpha_deg}^\circ}} = {Fsw:.2f} \mathrm{{N}}"
)

T2 = mu_obl * (Fn2 + Fs2)
T3 = mu_obl * (Fnw + Fsw)
Tw = 2 * T3
Tc = T2 + Tw

show_row(
    r"T_2 = \mu_{obl} \cdot (F_{n2} + F_{s2})",
    fr"T_2 = {mu_obl:.3f} \cdot ({Fn2:.2f} + {Fs2:.2f}) = {T2:.2f} \mathrm{{N}}"
)
show_row(
    r"T_3 = \mu_{obl} \cdot (F_{nw} + F_{sw})",
    fr"T_3 = {mu_obl:.3f} \cdot ({Fnw:.2f} + {Fsw:.2f}) = {T3:.2f} \mathrm{{N}}"
)
show_row(
    r"T_w = 2 \cdot T_3",
    fr"T_w = 2 \cdot {T3:.2f} = {Tw:.2f} \mathrm{{N}}"
)
show_row(
    r"T_c = T_y + T_w",
    fr"T_c = {T2:.2f} + {Tw:.2f} = {Tc:.2f} \mathrm{{N}}"
)

FSigma_max = Fs2 + Fsw
show_row(
    r"F_{\Sigma \max} = F_{s2} + F_{sw}",
    fr"F_{{\Sigma max}} = {Fs2:.2f} + {Fsw:.2f} = {FSigma_max:.2f} \mathrm{{N}}"
)

Fjmax = FSigma_max / nw_zaokr
show_row(
    r"F_{jmax} = \frac{F_{\Sigma max}}{n_w}",
    fr"F_{{jmax}} = \frac{{{FSigma_max:.2f}}}{{{nw_zaokr:.0f}}} = {Fjmax:.2f} \mathrm{{N}}"
)
# Parametry wymagane do wzoru:
# r   – promień
# l   – długość liniowego kontaktu (albo szerokość pasa)
# Fjmax – wyliczane wcześniej
# E1, v1, E2, v2 – parametry materiałowe (moduł Younga i liczba Poissona, dla dwóch ciał)

# Przykładowe suwak/selektory można dodać np.:
# ----- Parametry kontaktu w jednej linii jako boxy
col_r, col_l = st.columns(2)
col_r.metric("r [mm]", 1)
col_l.metric("l [mm]", 4.8)
r = 1         # mm
l = 4.8       # mm

# Jeśli chcesz też boxy dla E1, v1 itd., dodaj poniżej
E1 = 210000.0  # Przykładowo stal MPa
E2 = 210000.0
v1 = 0.3
v2 = 0.3

col_E1, col_E2, col_v1, col_v2 = st.columns(4)
col_E1.metric("E₁ [MPa]", E1)
col_E2.metric("E₂ [MPa]", E2)
col_v1.metric("ν₁", v1)
col_v2.metric("ν₂", v2)

# ----- Obliczenie p_Hmax (korzysta z Fjmax z poprzednich działań)
denominator = r * l * ((1-v1**2)/E1 + (1-v2**2)/E2)
if denominator > 0:
    pHmax = 0.564 * math.sqrt(Fjmax / denominator)
else:
    pHmax = float('nan')

# Rozdziel wzory na krótsze linie, ew. mniejsze fonty
def show_latex_row(formula, subst):
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<span style="font-size:16px;">${formula}$</span>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<span style="font-size:16px;">${subst}$</span>', unsafe_allow_html=True)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

st.latex(
    fr"p_{{H_{{max}}}} = 0.564 \cdot \sqrt{{ \dfrac{{F_{{jmax}}}}{{ r \cdot l \left( \frac{{1-v_1^2}}{{E_1}} + \frac{{1-v_2^2}}{{E_2}} \right) }} }} = 0.564 \cdot \sqrt{{ \dfrac{{{Fjmax:.2f}}}{{ {r} \cdot {l} \left( \frac{{1-{v1:.2f}^2}}{{{E1:.0f}}} + \frac{{1-{v2:.2f}^2}}{{{E2:.0f}}} \right) }} }} = {pHmax:.2f} \;\mathrm{{MPa}}"
)


def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Przykład wyświetlenia z obliczeniami:
def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# najpierw wylicz Pmin:
Pmin = F1 + Tc   # F1, Tc muszą być wyliczone wcześniej

# dla Twojego przykładu:
show_latex_row(
    r"P_{min} = F_1 + T_c",
    fr"P_{{min}} = {F1:.2f} + {Tc:.2f} = {Pmin:.2f}N"
)
def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Załóż, że Pmin jest już policzony wcześniej!
show_latex_row(
    r"P_p \geq 1{,}5 \cdot P_{min}",
    fr"P_p \geq 1.5 \cdot {Pmin:.2f} = {1.5*Pmin:.2f}N"
)
# Policzenie Pp zgodnie z wcześniejszym wzorem (np. zależność z wymagań technicznych, norm albo: Pp = 1.5 * Pmin)
Pp = 1.5 * Pmin

# Suwak do wyboru współczynnika do Pk (np. 1.3 do 2.0)
k_pk = st.slider("Współczynnik mnożący P_p", min_value=1.3, max_value=2.0, value=1.9, step=0.05, format="%.2f")

# Obliczenie Pk
Pk = k_pk * Pp

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Wzór i podstawienie na Pk
show_latex_row(
    r"P_k = k \cdot P_p",
    fr"P_k = {k_pk:.2f} \cdot {Pp:.2f} = {Pk:.2f}N"
)


fr = L  # domyślnie f_r = L
st.latex(fr"f_r = L = {L:.0f} \;\mathrm{{mm}}")

# Suwak do wyboru delty (przyjmij zakres 0.05 do 0.10 jak na obrazku)
delta = st.slider("Współczynnik odkształcenia sprężyny δ", min_value=0.05, max_value=0.10, value=0.10, step=0.01, format="%.2f")

# Zakładamy, że Pk jest policzone wcześniej
Pg = Pk / (1 - delta)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"P_g = \frac{P_k}{1 - \delta}",
    fr"P_g = \frac{{{Pk:.2f}}}{{1 - {delta:.2f}}} = {Pg:.2f}N"
)

# Pole do ręcznego wpisania współczynnika
P0_frac = st.number_input("Jaka część Pg stanowi P₀", min_value=0.01, max_value=0.33334, value=1/3, step=0.01, format="%.5f")
P0 = P0_frac * Pg   # Pg policzone wcześniej

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"P_0 = k \cdot P_g \quad \left( k \leq \frac{1}{3} \right)",
    fr"P_0 = {P0_frac:.2f} \cdot {Pg:.2f} = {P0:.2f}N"
)
# Załóż, że masz wyznaczone wartości: fr, Pk, P0, Pp
# fr = wartość (np. fr = L), Pk, P0, Pp policzone wcześniej

fk = fr * (Pk - P0) / (Pk - Pp)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"f_k = (f_p + f_r) = f_r \cdot \frac{P_k - P_0}{P_k - P_p}",
    fr"f_k = {fr:.2f} \cdot \frac{{{Pk:.2f} - {P0:.2f}}}{{{Pk:.2f} - {Pp:.2f}}} = {fk:.2f}"
)

# Załóż, że fr, P0, Pk, Pp są już policzone
f0 = fr * P0 / (Pk - Pp)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"f_0 = \frac{f_r \cdot P_0}{P_k - P_p}",
    fr"f_0 = \frac{{{fr:.2f} \cdot {P0:.2f}}}{{{Pk:.2f} - {Pp:.2f}}} = {f0:.2f}"
)

# Zakładamy, że masz już policzone: fk, f0
f = fk + f0

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"f = f_k + f_0",
    fr"f = {fk:.2f} + {f0:.2f} = {f:.2f}"
)
# Suwak do wyboru w
w = st.slider("Liczba zwojów w", min_value=7, max_value=10, value=8, step=1)

# Obliczenie k według wzoru
k = 1 + (5/4)*(1/w) + (7/8)*(1/w)**2 + (1/w)**3

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"k = 1 + \frac{5}{4} \left(\frac{1}{w}\right) + \frac{7}{8} \left(\frac{1}{w}\right)^2 + \left(\frac{1}{w}\right)^3",
    fr"k = 1 + \frac{{5}}{{4}} \left(\frac{{1}}{{{w}}}\right) + \frac{{7}}{{8}} \left(\frac{{1}}{{{w}}}\right)^2 + \left(\frac{{1}}{{{w}}}\right)^3 = {k:.4f}"
)

# Suwak wyboru tau_k w zakresie zalecanym przez normę (MPa)
tau_k = st.slider("Wybierz wartość dopuszczalnych naprężeń stycznych τₖ [MPa]", min_value=600, max_value=1000, value=800, step=10)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Ogólny warunek LaTeX + podst. podanego tau_k
show_latex_row(
    r"\tau_k \leq k_s",
    fr"\tau_k = {tau_k} \;\mathrm{{MPa}}"
)
import math

# Załóż, że masz już wyznaczone: Pk, w, k, tau_k (ze wcześniejszych kroków)
# Przykładowe wartości (podmień na zmienne używane aktualnie u siebie):
# Pk = ...
# w = ...
# k = ...
# tau_k = ...

d_wire = math.sqrt(8 * Pk * w * k / (math.pi * tau_k))

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"d' = \sqrt{\frac{8 \cdot P_K \cdot w \cdot k}{\pi \cdot \tau_k}}",
    fr"d' = \sqrt{{\frac{{8 \cdot {Pk:.2f} \cdot {w} \cdot {k:.4f}}}{{\pi \cdot {tau_k}}}}} = {d_wire:.3f}"
)
# Tabela wartości normatywnych (możesz rozszerzać wg potrzeb)
wire_diameters = [
    0.12, 0.14, 0.16, 0.18,
    0.20, 0.22, 0.25, 0.28,
    0.30, 0.32, 0.34, 0.36,
    0.38, 0.40, 0.43, 0.45,
    0.48, 0.50, 0.53, 0.56,
    0.60, 0.63, 0.65, 0.70,
    0.75, 0.80, 0.85, 0.90,
    0.95, 1.00, 1.05, 1.10,
    1.20, 1.25, 1.30, 1.40,
    1.50, 1.60, 1.70, 1.80,
    1.90, 2.00, 2.10, 2.25,
    2.40, 2.50, 2.60, 2.80
]

# Wyliczona wartość d' z wcześniejszych obliczeń (przykładowo):
# d_wire = ...  # wynik sqrt()

# Znajdź najmniejszy element w wire_diameters >= d_wire
d_norm = next((d for d in wire_diameters if d >= d_wire), None)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"d = \lceil d' \rceil_{norm}",
    fr"d = {d_norm:.2f} \;\mathrm{{mm}}"
)

st.markdown("*Wybrana średnica z szeregu normatywnego: **{:.2f} mm***".format(d_norm))

# Zakładam, że masz już wybrane/obliczone: w (liczba zwojów), d (średnica drutu, po zaokrągleniu normatywnym)
D = w * d_norm  # d_norm to zaokrąglona średnica z szeregu normatywnego

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"D = w \cdot d",
    fr"D = {w} \cdot {d_norm:.2f} = {D:.2f} \;\mathrm{{mm}}"
)
import math

# Przykładowe dane (podstaw swoje zmienne z wcześniejszych etapów):
G = 8e4  # MPa (jak w opisie)


zc = G * d_norm * f / (8 * Pk * w**3)

# Zaokrąglenie do najbliższej wartości całkowitej lub 0,5
zc_rounded = round(zc * 2) / 2

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

# Wzór i podstawienie
show_latex_row(
    r"z_c = \frac{G \cdot d \cdot f}{8 \cdot P_k \cdot w^3}",
    fr"z_c = \frac{{{G:.0f} \cdot {d_norm:.2f} \cdot {f:.2f}}}{{8 \cdot {Pk:.2f} \cdot {w}^3}} = {zc:.2f}"
)

# Dodatkowe wyświetlenie po zaokrągleniu
st.latex(fr"z_c^* = {zc_rounded:.1f}")

st.markdown("_Zaokrąglono do najbliższej wartości całkowitej lub 0,5: **{:.1f}**_".format(zc_rounded))

# Zakładam, że masz już policzone: fk (f_k) i f0 (f_0) ze wzorów wcześniejszych
f = fk + f0

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"f = f_k + f_0",
    fr"f = {fk:.3f} + {f0:.3f} = {f:.3f} \;\mathrm{{mm}}"
)
l0w = zc_rounded * d_norm

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"l_{0w} = z_c \cdot d",
    fr"l_{{0w}} = {zc_rounded:.1f} \cdot {d_norm:.2f} = {l0w:.2f} \;\mathrm{{mm}}"
)
# Założenie: D wyliczone wcześniej

z_option = st.radio(
    "Wybierz długość zaczepu Z:",
    options=["D", "2D"],
    index=0,
    format_func=lambda x: {"D": "D", "2D": "2·D"}[x]
)

Z = D if z_option == "D" else 2 * D

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"Z = D \quad \textrm{lub} \quad Z = 2D",
    fr"Z = {Z:.2f} \;\mathrm{{mm}}"
)
l0 = l0w + Z

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"l_0 = l_{0w} + Z",
    fr"l_0 = {l0w:.2f} + {Z:.2f} = {l0:.2f} \;\mathrm{{mm}}"
)
lk = l0 - f0 + f  # l0, f0, f wyznaczone w poprzednich krokach

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"l_k = l_0 - f_0 + f",
    fr"l_k = {l0:.2f} - {f0:.2f} + {f:.2f} = {lk:.2f} \;\mathrm{{mm}}"
)

lp = lk - fr  # lk oraz fr policzone/ustalone wcześniej

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"l_p = l_k - f_r",
    fr"l_p = {lk:.2f} - {fr:.2f} = {lp:.2f} \;\mathrm{{mm}}"
)

# Parametry dla węglika
vw = 0.17
Ew = 420000  # MPa

# Pobierz promień od użytkownika
r = st.number_input("Podaj promień styku r [mm]", min_value=0.01, max_value=100.0, value=4.0, step=0.01, format="%.1f")
# Pobierz wartości Tc i F2 lub przyjmij je z wcześniejszych obliczeń

Fk = Pk + F2
print(type(Tc), type(F2), type(r))
# Wzór skrócony dla dwóch identycznych materiałów:
pHmax = 0.578 * (Fk / (r**2 * (2 * (1 - vw**2) / Ew)**2))**(1/3)

def show_latex_row(formula, substitution):
    col1, col2 = st.columns(2)
    with col1:
        st.latex(formula)
    with col2:
        st.latex(substitution)
    st.markdown('<div style="margin-bottom:15px;"></div>', unsafe_allow_html=True)

show_latex_row(
    r"p_{H_{max}} = 0.578 \cdot \sqrt[3]{ \frac{F_k}{ r^2 \left[ 2 \left( \dfrac{1-v^2}{E} \right) \right]^2 } }",
    fr"p_{{H_{{max}}}} = 0.578 \cdot \sqrt[3]{{ \frac{{{Fk:.2f}}}{{ {r:.2f}^2 \left[ 2 \cdot \left( \frac{{1-{vw:.2f}^2}}{{{Ew:.0f}}} \right) \right]^2 }} }} = {pHmax:.2f} \;\mathrm{{MPa}}"
)

st.markdown("_Założone dane: węglik ($E = 420\\,000$ MPa, $v = 0.27$, obie strony); $F_k = P_c + F_2$_")
