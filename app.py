import tkinter as tk
from tkinter import messagebox
import math

def factorize(n):
    factors = []
    d = 2
    while d * d <= n:
        while (n % d) == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def euler_phi_calc(n):
    factors = set(factorize(n))
    res = n
    for p in factors:
        res = res * (p - 1) // p
    return res

def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('Modular inverse does not exist')
    else:
        return x % m

def discrete_log(g, h, p):
    # Baby-step giant-step
    m = int(math.ceil(math.sqrt(p - 1)))
    table = {}
    e = 1
    for j in range(m):
        table[e] = j
        e = (e * g) % p
    
    factor = modinv(pow(g, m, p), p)
    e = h
    for i in range(m):
        if e in table:
            return i * m + table[e]
        e = (e * factor) % p
    return None

def get_primitive_roots(p):
    if p == 2:
        return [1]
    phi = euler_phi_calc(p)
    factors = set(factorize(phi))
    roots = []
    for g in range(2, p):
        if math.gcd(g, p) != 1:
            continue
        flag = False
        for q in factors:
            if pow(g, phi // q, p) == 1:
                flag = True
                break
        if not flag:
            roots.append(g)
    return roots

# ==========================================
# Calculation Logic Functions
# ==========================================

def calc_euler_phi():
    try:
        n = int(entry_euler_n.get())
        phi = euler_phi_calc(n)
        messagebox.showinfo("Euler PHI", f"Phi({n}) = {phi}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_euler_exp():
    try:
        n = int(entry_euler_exp_n.get())
        phi = euler_phi_calc(n)
        e_str = entry_euler_exp_e.get()
        if e_str and e_str.isdigit():
            e = int(e_str)
            if math.gcd(e, phi) == 1:
                messagebox.showinfo("Result", f"E={e} is valid (coprime to {phi})")
            else:
                messagebox.showinfo("Result", f"E={e} is NOT valid (gcd is {math.gcd(e, phi)})")
        else:
            valid_es = [x for x in range(2, min(phi, 1000)) if math.gcd(x, phi) == 1]
            res_str = ",".join(map(str, valid_es[:20]))
            if len(valid_es) > 20: res_str += "..."
            entry_euler_exp_e.delete(0, tk.END)
            entry_euler_exp_e.insert(0, res_str)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_bbs():
    try:
        n = int(entry_bbs_n.get())
        x0 = int(entry_bbs_x0.get())
        seq = []
        x = x0
        for _ in range(10):
            x = (x * x) % n
            seq.append(x % 2)
        messagebox.showinfo("Bloom Bloom Shub", f"First 10 bits: {seq}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_enigma():
    try:
        p_str = entry_enigma_plugs.get()
        p = int(p_str) if p_str else 0
        h_str = entry_enigma_holes.get()
        h = int(h_str) if h_str else 26
        
        if 2*p > h:
            raise ValueError("Too many plugs for holes")
        plug_vars = math.factorial(h) // (math.factorial(h - 2*p) * math.factorial(p) * (2**p))
        messagebox.showinfo("Enigma", f"Plugboard combinations: {plug_vars}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_enigma_rotors():
    try:
        p_str = entry_enigma_plugs.get()
        p = int(p_str) if p_str else 0
        h_str = entry_enigma_holes.get()
        h = int(h_str) if h_str else 26
        r_str = entry_enigma_rotors.get()
        r = int(r_str) if r_str else 0
        plug_vars = math.factorial(h) // (math.factorial(h - 2*p) * math.factorial(p) * (2**p))
        rotor_vars = h ** r
        total = plug_vars * rotor_vars
        messagebox.showinfo("Enigma Variants", f"Total Key Variants: {total}\n(Plugs: {plug_vars}, Rotors: {rotor_vars})")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_rsa_ne():
    try:
        n = int(entry_rsa_ne_n.get())
        e = int(entry_rsa_ne_e.get())
        factors = factorize(n)
        if len(factors) != 2:
            raise ValueError(f"N should be a product of two primes, found factors: {factors}")
        p, q = factors
        phi = (p-1)*(q-1)
        d = modinv(e, phi)
        messagebox.showinfo("RSA Params", f"P = {p}\nQ = {q}\nPhi = {phi}\nD = {d}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_rsa_crypt():
    try:
        n = int(entry_rsa_crypt_n.get())
        e = int(entry_rsa_crypt_e.get())
        c = int(entry_rsa_crypt_c.get())
        factors = factorize(n)
        if len(factors) != 2:
            raise ValueError("N is not a product of 2 primes")
        p, q = factors
        phi = (p-1)*(q-1)
        d = modinv(e, phi)
        m = pow(c, d, n)
        entry_rsa_crypt_msg.delete(0, tk.END)
        entry_rsa_crypt_msg.insert(0, str(m))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_diffie():
    try:
        g = int(entry_dh_g.get())
        p = int(entry_dh_p.get())
        A = int(entry_dh_gx.get())
        B = int(entry_dh_gy.get())
        
        x = discrete_log(g, A, p)
        if x is not None:
            k = pow(B, x, p)
            entry_dh_k.delete(0, tk.END)
            entry_dh_k.insert(0, str(k))
        else:
            messagebox.showinfo("Error", "Could not find discrete log for x")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_rabin():
    try:
        n = int(entry_rabin_n.get())
        c = int(entry_rabin_c.get())
        factors = factorize(n)
        if len(factors) != 2:
            raise ValueError("N is not a product of 2 primes")
        p, q = factors
        
        mp = pow(c, (p+1)//4, p)
        mq = pow(c, (q+1)//4, q)
        
        g, yp, yq = egcd(p, q)
        
        r1 = (yp * p * mq + yq * q * mp) % n
        r2 = n - r1
        r3 = (yp * p * mq - yq * q * mp) % n
        r4 = n - r3
        
        roots = sorted(list(set([r1, r2, r3, r4])))
        entry_rabin_msg.delete(0, tk.END)
        entry_rabin_msg.insert(0, ",".join(map(str, roots)))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_elgamal_sign():
    try:
        p = int(entry_elgamal_sign_p.get())
        g = int(entry_elgamal_sign_g.get())
        A = int(entry_elgamal_sign_a.get())
        x = discrete_log(g, A, p)
        if x is not None:
            messagebox.showinfo("ElGamal Sign", f"Private Key x = {x}")
        else:
            messagebox.showinfo("Error", "Could not find discrete log")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_elgamal_enc():
    try:
        p = int(entry_elgamal_enc_p.get())
        roots = get_primitive_roots(p)
        res = ",".join(map(str, roots[:10]))
        if len(roots) > 10: res += "..."
        entry_elgamal_enc_g.delete(0, tk.END)
        entry_elgamal_enc_g.insert(0, res)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_rsa_crt():
    try:
        p = int(entry_rsa_crt_p.get())
        q = int(entry_rsa_crt_q.get())
        cp = int(entry_rsa_crt_cp.get())
        cq = int(entry_rsa_crt_cq.get())
        
        g, yp, yq = egcd(p, q)
        c = (cq * yp * p + cp * yq * q) % (p * q)
        # To avoid negative numbers due to egcd
        c = c % (p * q)
        messagebox.showinfo("RSA CRT", f"C = {c}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_net_params():
    try:
        n = int(entry_net_n.get())
        e = int(entry_net_e.get())
        dp_str = entry_net_dp.get()
        dq_str = entry_net_dq.get()
        
        if dp_str:
            dp = int(dp_str)
            val = e * dp - 1
            p = None
            for k in range(1, e + 1):
                if val % k == 0:
                    cand_p1 = val // k
                    cand_p = cand_p1 + 1
                    if cand_p > 1 and n % cand_p == 0:
                        p = cand_p
                        break
            if p:
                q = n // p
                messagebox.showinfo(".NET Params", f"Found P = {p}\nQ = {q}")
            else:
                messagebox.showinfo("Error", "Could not find P")
        elif dq_str:
            dq = int(dq_str)
            val = e * dq - 1
            q = None
            for k in range(1, e + 1):
                if val % k == 0:
                    cand_q1 = val // k
                    cand_q = cand_q1 + 1
                    if cand_q > 1 and n % cand_q == 0:
                        q = cand_q
                        break
            if q:
                p = n // q
                messagebox.showinfo(".NET Params", f"Found P = {p}\nQ = {q}")
            else:
                messagebox.showinfo("Error", "Could not find Q")
        else:
            messagebox.showinfo("Error", "Please provide either Dp or Dq")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def calc_generators():
    try:
        n = int(entry_gen_n.get())
        phi = euler_phi_calc(n)
        phi_factors = set(factorize(phi))
        
        def is_primitive_root(g, n, phi, phi_factors):
            if math.gcd(g, n) != 1:
                return False
            for q in phi_factors:
                if pow(g, phi // q, n) == 1:
                    return False
            return True

        roots = []
        for g in range(1, n):
            if is_primitive_root(g, n, phi, phi_factors):
                roots.append(g)
                if len(roots) >= 15:
                    break
        
        if roots:
            res = ",".join(map(str, roots))
            if len(roots) >= 15: res += "..."
            messagebox.showinfo("Possible Generators", f"Generators: {res}")
        else:
            messagebox.showinfo("Possible Generators", "No generators exist for this N")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ==========================================
# Main Application Window Setup
# ==========================================
root = tk.Tk()
root.title("Computer Security Exam Calculator")
root.geometry("1100x700")
root.configure(padx=10, pady=10)

# Create 4 main column frames to match the layout
col1 = tk.Frame(root, padx=10)
col1.grid(row=0, column=0, sticky="n")

col2 = tk.Frame(root, padx=10)
col2.grid(row=0, column=1, sticky="n")

col3 = tk.Frame(root, padx=10)
col3.grid(row=0, column=2, sticky="n")

col4 = tk.Frame(root, padx=10)
col4.grid(row=0, column=3, sticky="n")

# ==========================================
# COLUMN 1
# ==========================================
# --- Euler PHI ---
tk.Label(col1, text="Euler PHI", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(10, 5))
tk.Label(col1, text="N:").grid(row=1, column=0, sticky="e")
entry_euler_n = tk.Entry(col1, width=15)
entry_euler_n.grid(row=1, column=1, padx=5)
tk.Button(col1, text="Calculate", command=calc_euler_phi).grid(row=1, column=2)

# --- Euler PHI check Exponent ---
tk.Label(col1, text="Euler PHI check Exponent", font=("Arial", 10, "bold")).grid(row=2, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col1, text="N:").grid(row=3, column=0, sticky="e")
entry_euler_exp_n = tk.Entry(col1, width=15)
entry_euler_exp_n.grid(row=3, column=1, padx=5)
tk.Label(col1, text="E:").grid(row=4, column=0, sticky="e")
entry_euler_exp_e = tk.Entry(col1, width=15)
entry_euler_exp_e.grid(row=4, column=1, padx=5)
tk.Button(col1, text="Calculate", command=calc_euler_exp).grid(row=3, column=2, rowspan=2)

# --- Bloom Bloom Shub ---
tk.Label(col1, text="Bloom Bloom Shub", font=("Arial", 10, "bold")).grid(row=5, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col1, text="N:").grid(row=6, column=0, sticky="e")
entry_bbs_n = tk.Entry(col1, width=15)
entry_bbs_n.grid(row=6, column=1, padx=5)
tk.Label(col1, text="X0:").grid(row=7, column=0, sticky="e")
entry_bbs_x0 = tk.Entry(col1, width=15)
entry_bbs_x0.grid(row=7, column=1, padx=5)
tk.Button(col1, text="Calculate", command=calc_bbs).grid(row=6, column=2, rowspan=2)

# --- Enigma ---
tk.Label(col1, text="Enigma", font=("Arial", 10, "bold")).grid(row=8, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col1, text="Plugs:").grid(row=9, column=0, sticky="e")
entry_enigma_plugs = tk.Entry(col1, width=15)
entry_enigma_plugs.grid(row=9, column=1, padx=5)
tk.Label(col1, text="Holes:").grid(row=10, column=0, sticky="e")
entry_enigma_holes = tk.Entry(col1, width=15)
entry_enigma_holes.grid(row=10, column=1, padx=5)
entry_enigma_holes.insert(0, "26")
tk.Button(col1, text="Calculate", command=calc_enigma).grid(row=9, column=2, rowspan=2)

enigma_var = tk.IntVar()
tk.Checkbutton(col1, text="Calculate Key Variants", variable=enigma_var).grid(row=11, column=0, columnspan=2, sticky="w", pady=5)
tk.Label(col1, text="Rotors:").grid(row=12, column=0, sticky="e")
entry_enigma_rotors = tk.Entry(col1, width=15)
entry_enigma_rotors.grid(row=12, column=1, padx=5)
tk.Button(col1, text="Calculate", command=calc_enigma_rotors).grid(row=12, column=2)

# ==========================================
# COLUMN 2
# ==========================================
# --- RSA with N and E ---
tk.Label(col2, text="RSA with N and E", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(10, 5))
tk.Label(col2, text="N:").grid(row=1, column=0, sticky="e")
entry_rsa_ne_n = tk.Entry(col2, width=15)
entry_rsa_ne_n.grid(row=1, column=1, padx=5)
tk.Label(col2, text="E:").grid(row=2, column=0, sticky="e")
entry_rsa_ne_e = tk.Entry(col2, width=15)
entry_rsa_ne_e.grid(row=2, column=1, padx=5)
tk.Button(col2, text="Calculate", command=calc_rsa_ne).grid(row=1, column=2, rowspan=2)

# --- RSA with N,E,Crypt Message ---
tk.Label(col2, text="RSA with N,E,Crypt Message", font=("Arial", 10, "bold")).grid(row=3, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col2, text="N:").grid(row=4, column=0, sticky="e")
entry_rsa_crypt_n = tk.Entry(col2, width=15)
entry_rsa_crypt_n.grid(row=4, column=1, padx=5)
tk.Label(col2, text="E:").grid(row=5, column=0, sticky="e")
entry_rsa_crypt_e = tk.Entry(col2, width=15)
entry_rsa_crypt_e.grid(row=5, column=1, padx=5)
tk.Label(col2, text="C:").grid(row=6, column=0, sticky="e")
entry_rsa_crypt_c = tk.Entry(col2, width=15)
entry_rsa_crypt_c.grid(row=6, column=1, padx=5)
tk.Label(col2, text="Possible Message:").grid(row=7, column=0, sticky="e")
entry_rsa_crypt_msg = tk.Entry(col2, width=15)
entry_rsa_crypt_msg.grid(row=7, column=1, padx=5)
tk.Button(col2, text="Calculate", command=calc_rsa_crypt).grid(row=4, column=2, rowspan=3)

# --- Diffie Hellman Key Exchange ---
tk.Label(col2, text="Diffie Hellman Key Exchange", font=("Arial", 10, "bold")).grid(row=8, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col2, text="G:").grid(row=9, column=0, sticky="e")
entry_dh_g = tk.Entry(col2, width=15)
entry_dh_g.grid(row=9, column=1, padx=5)
tk.Label(col2, text="P:").grid(row=10, column=0, sticky="e")
entry_dh_p = tk.Entry(col2, width=15)
entry_dh_p.grid(row=10, column=1, padx=5)
tk.Label(col2, text="G^X:").grid(row=11, column=0, sticky="e")
entry_dh_gx = tk.Entry(col2, width=15)
entry_dh_gx.grid(row=11, column=1, padx=5)
tk.Label(col2, text="G^Y:").grid(row=12, column=0, sticky="e")
entry_dh_gy = tk.Entry(col2, width=15)
entry_dh_gy.grid(row=12, column=1, padx=5)
tk.Label(col2, text="k1, k2...:").grid(row=13, column=0, sticky="e")
entry_dh_k = tk.Entry(col2, width=15)
entry_dh_k.grid(row=13, column=1, padx=5)
tk.Button(col2, text="Calculate", command=calc_diffie).grid(row=10, column=2, rowspan=2)

# ==========================================
# COLUMN 3
# ==========================================
# --- Rabin ---
tk.Label(col3, text="Rabin", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(10, 5))
tk.Label(col3, text="N:").grid(row=1, column=0, sticky="e")
entry_rabin_n = tk.Entry(col3, width=15)
entry_rabin_n.grid(row=1, column=1, padx=5)
tk.Label(col3, text="C:").grid(row=2, column=0, sticky="e")
entry_rabin_c = tk.Entry(col3, width=15)
entry_rabin_c.grid(row=2, column=1, padx=5)
tk.Label(col3, text="Possible Message:").grid(row=3, column=0, sticky="e")
entry_rabin_msg = tk.Entry(col3, width=15)
entry_rabin_msg.grid(row=3, column=1, padx=5)
tk.Button(col3, text="Calculate", command=calc_rabin).grid(row=1, column=2, rowspan=2)

# --- ElGamal Sign ---
tk.Label(col3, text="ElGamal Sign", font=("Arial", 10, "bold")).grid(row=4, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col3, text="P:").grid(row=5, column=0, sticky="e")
entry_elgamal_sign_p = tk.Entry(col3, width=15)
entry_elgamal_sign_p.grid(row=5, column=1, padx=5)
tk.Label(col3, text="G:").grid(row=6, column=0, sticky="e")
entry_elgamal_sign_g = tk.Entry(col3, width=15)
entry_elgamal_sign_g.grid(row=6, column=1, padx=5)
tk.Label(col3, text="A:").grid(row=7, column=0, sticky="e")
entry_elgamal_sign_a = tk.Entry(col3, width=15)
entry_elgamal_sign_a.grid(row=7, column=1, padx=5)
tk.Button(col3, text="Calculate", command=calc_elgamal_sign).grid(row=5, column=2, rowspan=2)

# --- ElGamal Encrypt ---
tk.Label(col3, text="ElGamal Encrypt", font=("Arial", 10, "bold")).grid(row=8, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col3, text="P:").grid(row=9, column=0, sticky="e")
entry_elgamal_enc_p = tk.Entry(col3, width=15)
entry_elgamal_enc_p.grid(row=9, column=1, padx=5)
tk.Label(col3, text="Possible G:").grid(row=10, column=0, sticky="e")
entry_elgamal_enc_g = tk.Entry(col3, width=15)
entry_elgamal_enc_g.grid(row=10, column=1, padx=5)
tk.Button(col3, text="Calculate", command=calc_elgamal_enc).grid(row=9, column=2, rowspan=2)

# --- RSA WITH P Q C_P,C_Q ---
tk.Label(col3, text="RSA WITH P Q C_P,C_Q", font=("Arial", 10, "bold")).grid(row=11, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col3, text="P:").grid(row=12, column=0, sticky="e")
entry_rsa_crt_p = tk.Entry(col3, width=15)
entry_rsa_crt_p.grid(row=12, column=1, padx=5)
tk.Label(col3, text="Q:").grid(row=13, column=0, sticky="e")
entry_rsa_crt_q = tk.Entry(col3, width=15)
entry_rsa_crt_q.grid(row=13, column=1, padx=5)
tk.Label(col3, text="C_P:").grid(row=14, column=0, sticky="e")
entry_rsa_crt_cp = tk.Entry(col3, width=15)
entry_rsa_crt_cp.grid(row=14, column=1, padx=5)
tk.Label(col3, text="C_Q:").grid(row=15, column=0, sticky="e")
entry_rsa_crt_cq = tk.Entry(col3, width=15)
entry_rsa_crt_cq.grid(row=15, column=1, padx=5)
tk.Button(col3, text="Calculate", command=calc_rsa_crt).grid(row=12, column=2, rowspan=2)

# ==========================================
# COLUMN 4
# ==========================================
# --- .NET with N,E,Dp,Dq ---
tk.Label(col4, text=".NET with N,E,Dp,Dq", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(10, 5))
tk.Label(col4, text="N:").grid(row=1, column=0, sticky="e")
entry_net_n = tk.Entry(col4, width=15)
entry_net_n.grid(row=1, column=1, padx=5)
tk.Label(col4, text="E:").grid(row=2, column=0, sticky="e")
entry_net_e = tk.Entry(col4, width=15)
entry_net_e.grid(row=2, column=1, padx=5)
tk.Label(col4, text="Dp:").grid(row=3, column=0, sticky="e")
entry_net_dp = tk.Entry(col4, width=15)
entry_net_dp.grid(row=3, column=1, padx=5)
tk.Label(col4, text="Dq:").grid(row=4, column=0, sticky="e")
entry_net_dq = tk.Entry(col4, width=15)
entry_net_dq.grid(row=4, column=1, padx=5)
tk.Button(col4, text="Calculate", command=calc_net_params).grid(row=1, column=2, rowspan=2)

# --- Possible Generators ---
tk.Label(col4, text="Possible Generators", font=("Arial", 10, "bold")).grid(row=5, column=0, columnspan=2, sticky="w", pady=(20, 5))
tk.Label(col4, text="N:").grid(row=6, column=0, sticky="e")
entry_gen_n = tk.Entry(col4, width=15)
entry_gen_n.grid(row=6, column=1, padx=5)
tk.Button(col4, text="Calculate", command=calc_generators).grid(row=6, column=2)

# Start the application loop
root.mainloop()
