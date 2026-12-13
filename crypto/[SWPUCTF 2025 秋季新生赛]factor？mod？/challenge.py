from Crypto.Util.number import getPrime, inverse, bytes_to_long, GCD

FLAG = b"NSSCTF{*******}"

p = getPrime(496)    
q = getPrime(16)     
N = p * q
phi = (p - 1) * (q - 1)

for k_candidate in range(2, 200):
    e_candidate = 65537 * k_candidate + 1
    if GCD(e_candidate, phi) == 1:
        k = k_candidate
        e = e_candidate
        break

d = inverse(e, phi)
m = bytes_to_long(FLAG)
c = pow(m, e, N)


print(f"N = {N}")
print(f"c = {c}")
print(f"e_mod_65537 = {e % 65537}")   
print(f"PHI_mod_65537 = {phi % 65537}")

# N = 7766768698831459057447624753799597048605145237159899787468949300915452509464565099496679099145810975822175634998097262892579678554704760323902554901001931
# c = 3032034114991327495494398063970483186189941361342590220935258419146172566936781482456512156238329348954750763279841189333666924656636066281016492074315344
# e mod 65537 = 1
# PHI_mod_65537 = 43577