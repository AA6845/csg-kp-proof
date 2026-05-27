#!/usr/bin/env python3
# =============================================================================
# CSG-KP CORE  --  Herleitungskern (Single Source of Truth)
# -----------------------------------------------------------------------------
# Leitet ALLE theoretischen Groessen aus erster Hand her. Nichts hardcoded ausser:
#   (i)  universeller Gilkey-Waermekern-Koeffizient b4   (mathematischer Satz)
#   (ii) Feldinhalt: Maxwell-Feld + 2 Faddeev-Popov-Ghosts (Strukturwahl)
#   (iii) Geometrie: Einheits-S^4 (der konforme Fixpunkt)
# Daraus folgt a_gamma = 31/180 RECHNERISCH, und alles weitere aus a_gamma.
# Querverifikation: numerische Spektral-zeta(0) auf S^4 (unabhaengige Methode).
#
# Status-Tags je Groesse:
#   DERIVED    = aus a_gamma + Topologie + Fixpunkt hergeleitet
#   INPUT      = strukturelle Eingabe, NICHT aus a_gamma ableitbar (z.B. Reheating-N)
#   CONTINGENT = Size-/Skalengroesse, per Grenzsatz NICHT ableitbar (Magnitude)
# =============================================================================
import sympy as sp

pi = sp.pi

# --- Geometrie der Einheits-S^4 (der Fixpunkt) -------------------------------
R    = sp.Integer(12)                 # Kruemmungsskalar: R = n(n-1) = 12
Ric2 = R**2/4                         # |Ric|^2  (maximal symmetrisch)
Riem2= R**2/6                         # |Riem|^2
E4   = Riem2 - 4*Ric2 + R**2          # Euler-Dichte (konstant auf S^4)
Vol  = sp.Rational(8,3)*pi**2         # Vol(S^4, Einheitsradius)

chi  = sp.simplify(E4*Vol/(32*pi**2)) # Gauss-Bonnet:  chi = int(E4)/(32 pi^2)  -> 2
C_Q  = sp.simplify(4*pi**2*chi)       # Gesamt-Q-Kruemmung (konf.-flach) = 4 pi^2 chi -> 8 pi^2

# --- Gilkey-b4 (Waermekern-Konstantterm = zeta(0) + dim ker) -----------------
# Geschlossene Mfgkt: Totalableitungen (E;kk, R;kk) fallen weg.
#   (16 pi^2) b4 = (1/360) [ 60 R trE + 180 trE^2 + 30 trOmega^2
#                            + trI (5 R^2 - 2|Ric|^2 + 2|Riem|^2) ] integriert
def _b4(trE, trE2, trOmega2, trI):
    I = 60*R*trE + 180*trE2 + 30*trOmega2 + trI*(5*R**2 - 2*Ric2 + 2*Riem2)
    return sp.nsimplify(sp.simplify(sp.Rational(1,1)/(16*pi**2) * sp.Rational(1,360) * I * Vol))

# Konformer Skalar (Kalibrierung; keine Nullmode):  E = -R/6
b4_scalar = _b4(trE=-R/6,  trE2=(R/6)**2,    trOmega2=0,      trI=1)
# Maxwell-Vektoroperator -nabla^2 + Ric:  E^mu_nu = -R^mu_nu = -(R/4) d ; Omega = Riemann
b4_vector = _b4(trE=-R,    trE2=(R/4)**2*4,  trOmega2=-Riem2, trI=4)
# Ghost (minimaler Skalar):  E = 0  (=zeta(0)+1 Nullmode)
b4_ghost  = _b4(trE=0,     trE2=0,           trOmega2=0,      trI=1)

# Maxwell-Anomalie = Vektor - 2 Ghosts (Faddeev-Popov)
zeta_Maxwell = sp.simplify(b4_vector - 2*b4_ghost)      # -> -31/45
a_gamma      = sp.simplify(-zeta_Maxwell/(2*chi))       # -> 31/180   (Photon-Typ-A-Anomalie)

# --- Downstream: alles aus a_gamma -------------------------------------------
R_E      = sp.simplify(a_gamma / C_Q)                   # Q-Kruemmungs-Ladungsverhaeltnis
Omega_L  = sp.simplify(2*chi*a_gamma)                   # = 31/45   (Form-Seite)
Omega_m_flat = sp.simplify(1 - Omega_L)                # = 14/45  (Omega_K=0-Idealisierung, exakt, DERIVED)
w0, wa   = sp.Integer(-1), sp.Integer(0)                # de-Sitter-Fixpunkt: Vakuum-EoS, kein Fluss

# Inflation (anomalie-induzierte Starobinsky-R^2): Funktionen von N (Reheating).
N = sp.Symbol('N', positive=True)
n_s_of_N = 1 - 2/N
r_of_N   = 12/N**2
N_lo, N_hi = sp.Integer(50), sp.Integer(60)             # INPUT-Band (nicht aus a_gamma)
n_s_band = (sp.nsimplify(n_s_of_N.subs(N,N_lo)), sp.nsimplify(n_s_of_N.subs(N,N_hi)))
r_band   = (sp.nsimplify(r_of_N.subs(N,N_hi)),   sp.nsimplify(r_of_N.subs(N,N_lo)))  # (min,max)

# --- v7-Groessen: Raumwinkel, Bridge-Praemisse, Magnitude-Proposal -----------
omega      = sp.sqrt(2*C_Q)                          # C_Q = 1/2 omega^2  -> omega = 4 pi
two_chi    = sp.simplify(2*chi)                      # Euler-Faktor = 4
int_anom   = sp.simplify(-2*chi*a_gamma)             # int. Spuranomalie = -Omega_Lambda = -31/45
OmK_bridge = sp.simplify(2*chi*a_gamma**2/C_Q)       # Bridge-PRAEMISSE: |Omega_K| = a_gamma^2/(2 pi^2)
Omega_m    = sp.simplify(1 - Omega_L - OmK_bridge)    # Closure 1=Om+OL+OK inkl. Omega_K -> ~0.30961 (paper-konsistent; haengt an Bridge-Praemisse)
mu         = sp.simplify((6*chi*a_gamma)**sp.Rational(1,4))   # Carrier-Multiplikator
Lambda_LP2 = sp.simplify((two_chi)**3 * sp.exp(-3*C_Q*mu))    # Magnitude-PROPOSAL; Exponent 24pi^2 ist CosMIns (umgedeutet als 3 C_Q)
I_c        = omega                                   # CosMIn-Informationszahl = Raumwinkel 4 pi

def f(x, n=10):
    return float(sp.N(x, n))

# --- Ergebnis-Registry (Single Source of Truth) ------------------------------
# (name, symbol_exact, float_or_None, status, provenance)
RESULTS = [
 ("chi",          chi,        f(chi),       "DERIVED",    "Gauss-Bonnet: int(E4)/(32 pi^2) auf S^4"),
 ("C_Q",          C_Q,        None,         "DERIVED",    "Gesamt-Q-Kruemmung konf.-flacher 4-Mfgkt = 4 pi^2 chi"),
 ("b4_scalar",    b4_scalar,  f(b4_scalar), "DERIVED",    "Gilkey-b4 konf. Skalar (Kalibrierung, =-1/90)"),
 ("b4_vector",    b4_vector,  f(b4_vector), "DERIVED",    "Gilkey-b4 Maxwell-Vektoroperator (-nabla^2+Ric)"),
 ("b4_ghost",     b4_ghost,   f(b4_ghost),  "DERIVED",    "Gilkey-b4 Ghost (min. Skalar), =zeta(0)+1 Nullmode"),
 ("zeta_Maxwell", zeta_Maxwell, f(zeta_Maxwell), "DERIVED","b4_vector - 2 b4_ghost (Faddeev-Popov)"),
 ("a_gamma",      a_gamma,    f(a_gamma),   "DERIVED",    "-zeta_Maxwell(0)/(2 chi) = Photon-Typ-A-Anomalie"),
 ("R_E",          R_E,        f(R_E),       "DERIVED",    "a_gamma / C_Q"),
 ("Omega_Lambda", Omega_L,    f(Omega_L),   "DERIVED",    "2 chi a_gamma"),
 ("Omega_m_flat", Omega_m_flat, f(Omega_m_flat), "DERIVED", "1 - Omega_Lambda (Omega_K=0-Idealisierung, exakt 14/45)"),
 ("Omega_m",      Omega_m,    f(Omega_m),   "PREMISE",    "Closure 1=Om+OL+OK inkl. Omega_K (~0.30961, paper-konsistent); haengt an Bridge-Praemisse"),
 ("w0",           w0,         f(w0),        "CONDITIONAL","w=-1 NUR aus Identifikation DE=echte CC, nicht dynamisch aus a_gamma; DESI DR2 favorisiert evolvierendes w"),
 ("wa",           wa,         f(wa),        "CONDITIONAL","kein Fluss = de-Sitter-Fixpunkt-Idealisierung, kein Theorem"),
 ("sign_Omega_K", None,       None,         "CONDITIONAL","Vorzeichen KEIN Theorem: Kappenzweig->Lorentz-Map ist Teil des Diktums. |Omega_K| ist die robuste Vorhersage; Vorzeichen offen (Euclid-Test). Euklid.-kompakte S^4 legt naiv geschlossen nahe, Paper-Vorhersage offen (+)."),
 ("omega",        omega,      f(omega),     "DERIVED",    "Raumwinkel: C_Q = 1/2 omega^2 -> omega = 4 pi"),
 ("two_chi",      two_chi,    f(two_chi),   "DERIVED",    "Euler-Faktor 2 chi"),
 ("int_anomaly",  int_anom,   f(int_anom),  "DERIVED",    "integrierte Spuranomalie = -2 chi a_gamma = -Omega_Lambda"),
 ("I_c",          I_c,        f(I_c),       "DERIVED",    "CosMIn-Informationszahl = omega = 4 pi (matcht Daten)"),
 ("mu",           mu,         f(mu),        "DERIVED",    "Carrier-Multiplikator (6 chi a_gamma)^(1/4)"),
 ("|Omega_K|",    OmK_bridge, f(OmK_bridge),"PREMISE",    "Bridge: R_E=|Omega_K|/Omega_L -> a_gamma^2/(2 pi^2); Grenzsatz: Size, kein Theorem"),
 ("n_s",          None,       None,         "DERIVED(fn)","1 - 2/N (Starobinsky-R^2); Band ueber N"),
 ("r",            None,       None,         "DERIVED(fn)","12/N^2 (Starobinsky-R^2); Band ueber N"),
 ("N_efold",      None,       None,         "INPUT",      "Reheating-e-folds, Band 50-60 (nicht aus a_gamma)"),
 ("Lambda*L_P^2", Lambda_LP2, f(Lambda_LP2),"PROPOSAL",   "(2chi)^3 exp(-3 C_Q mu). Exponent 24pi^2 = CosMIns publizierter Wert (Padmanabhan: 3 exp(-24pi^2 mu)), NICHT eigen; hier umgedeutet als 3 C_Q = 6 pi N. Eigenbeitrag: Umdeutung + Praefaktor 64 statt 3 + parameterfreies mu. Grenzsatz: Size, kein Test"),
]

def derived_floats():
    """Kompakte Map name->float fuer Pipeline/Paper (nur bezifferte Groessen)."""
    d = {name: fl for name,_,fl,_,_ in RESULTS if fl is not None}
    d["n_s_lo"], d["n_s_hi"] = f(n_s_band[0]), f(n_s_band[1])
    d["r_lo"],   d["r_hi"]   = f(r_band[0]),   f(r_band[1])
    d["N_lo"],   d["N_hi"]   = int(N_lo), int(N_hi)
    return d

def spectral_crosscheck(Lmax=2500, dps=30):
    """Unabhaengige Bestaetigung von a_gamma ueber numerische Spektral-zeta(0) auf S^4.
    Heat-Kernel-Konstantterm: t^2 K(t) = a0 + a1 t + a2 t^2 +... ; zeta(0)=a2-dim ker."""
    import mpmath as mp
    mp.mp.dps = dps
    def zeta0(gen, deg=8):
        ts=[mp.mpf(1)/n for n in (8,10,12,14,16,18,20,22,24)]
        A=mp.matrix(len(ts),deg+1); b=mp.matrix(len(ts),1)
        for i,t in enumerate(ts):
            K=mp.mpf(0)
            for lam,d in gen(): K+=d*mp.e**(-lam*t)
            f=t*t*K
            for j in range(deg+1): A[i,j]=t**j
            b[i]=f
        AT=A.T
        return mp.lu_solve(AT*A,AT*b)[2]
    scal = lambda: ((mp.mpf((L+1)*(L+2)), mp.mpf((2*L+3)*(L+1)*(L+2))/6) for L in range(0,Lmax))
    vecT = lambda: ((mp.mpf((L+1)*(L+2)), mp.mpf(L*(L+3)*(2*L+3))/2)     for L in range(1,Lmax))
    mins = lambda: ((mp.mpf(L*(L+3)),     mp.mpf((2*L+3)*(L+1)*(L+2))/6) for L in range(1,Lmax))
    zS  = zeta0(scal)                 # konf. Skalar  -> -1/90 (Methoden-Kalibrierung)
    zVT = zeta0(vecT)                 # transversaler Vektor (koexakt) -> 19/30
    zMS = zeta0(mins)                 # minimaler Skalar (=exakter 1-Form-Teil) -> -61/90
    b4_vector = zVT + zMS             # Hodge-Delta_1 = transversal (+) exakt  -> -2/45
    b4_ghost  = zMS + 1               # +1 Nullmode  -> 29/90
    zMax      = b4_vector - 2*b4_ghost                          # -> -31/45
    return {"scalar": zS, "vectorT": zVT, "minscalar": zMS,
            "b4_vector": b4_vector, "b4_ghost": b4_ghost,
            "zeta_Maxwell": zMax, "a_gamma": -zMax/4}

def certify():
    """Hart: assertiert jede D-Schicht-Identitaet symbolisch + unabh. Spektral-Check.
    Wirft AssertionError bei Abweichung (Exit-Code != 0)."""
    checks = {
        "chi": (chi, 2), "C_Q": (C_Q, 8*pi**2), "omega": (omega, 4*pi),
        "b4_scalar": (b4_scalar, sp.Rational(-1,90)),
        "b4_vector": (b4_vector, sp.Rational(-2,45)),
        "b4_ghost":  (b4_ghost,  sp.Rational(29,90)),
        "zeta_Maxwell": (zeta_Maxwell, sp.Rational(-31,45)),
        "a_gamma": (a_gamma, sp.Rational(31,180)),
        "R_E": (R_E, sp.Rational(31,1440)/pi**2),
        "Omega_Lambda": (Omega_L, sp.Rational(31,45)),
        "Omega_m_flat": (Omega_m_flat, sp.Rational(14,45)),
        "closure": (Omega_m + Omega_L + OmK_bridge, sp.Integer(1)),
        "int_anomaly": (int_anom, sp.Rational(-31,45)),
    }
    for k,(got,exp) in checks.items():
        assert sp.simplify(got-exp)==0, "FAIL %s: %s != %s" % (k, got, exp)
    c = spectral_crosscheck()
    assert abs(float(c["a_gamma"]) - 31/180) < 1e-6, "FAIL spektral a_gamma"
    assert abs(float(c["zeta_Maxwell"]) + 31/45) < 1e-6, "FAIL spektral zeta_Maxwell"
    return True

def report():
    print("="*70)
    print("CSG-KP CORE  --  Herleitung (Single Source of Truth)")
    print("="*70)
    print("Geometrie: Einheits-S^4,  R=%s,  |Ric|^2=%s,  |Riem|^2=%s,  Vol=%s" % (R,Ric2,Riem2,sp.simplify(Vol)))
    print("-"*70)
    for name, ex, fl, status, prov in RESULTS:
        sym = "" if ex is None else sp.sstr(ex)
        val = "" if fl is None else ("= %.6g" % fl)
        print(f"  {name:13s} {sym:>12s} {val:>14s}  [{status}]  {prov}")
    print("-"*70)
    print("  n_s-Band (N=%d-%d): %.4f .. %.4f      r-Band: %.4f .. %.4f"
          % (int(N_lo),int(N_hi), f(n_s_band[0]), f(n_s_band[1]), f(r_band[0]), f(r_band[1])))

if __name__ == "__main__":
    import sys
    report()
    if "--verify" in sys.argv:
        print("\n[SPEKTRAL-CROSSCHECK] unabhaengige numerische zeta(0) auf S^4:")
        c = spectral_crosscheck()
        print("  zeta_scalar(0)   ~ %.8f   (exakt -1/90  = %.8f)" % (float(c["scalar"]),    -1/90))
        print("  zeta_vectorT(0)  ~ %.8f   (exakt 19/30  = %.8f)" % (float(c["vectorT"]),    19/30))
        print("  zeta_minscalar(0)~ %.8f   (exakt -61/90 = %.8f)" % (float(c["minscalar"]),  -61/90))
        print("  b4_vector        ~ %.8f   (exakt -2/45  = %.8f)" % (float(c["b4_vector"]),  -2/45))
        print("  b4_ghost         ~ %.8f   (exakt 29/90  = %.8f)" % (float(c["b4_ghost"]),    29/90))
        print("  zeta_Maxwell(0)  ~ %.8f   (exakt -31/45 = %.8f)" % (float(c["zeta_Maxwell"]),-31/45))
        print("  a_gamma          ~ %.8f   (exakt 31/180 = %.8f)" % (float(c["a_gamma"]),     31/180))
        try:
            certify()
            print("\n[CERTIFY] alle D-Schicht-Identitaeten + Spektral-Check bestanden -> EXIT 0")
            sys.exit(0)
        except AssertionError as e:
            print("\n[CERTIFY] %s -> EXIT 1" % e); sys.exit(1)
