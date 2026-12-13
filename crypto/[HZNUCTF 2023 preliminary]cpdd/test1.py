from Crypto.Util.number import *
from morse3 import *

a = "cccc,ppcc,pc,ccp,pcpc,p,ccpc,ppppcpp,pccppppcppccccc,pppccpcccppcccp,pcpcpcppccpcpcc,ppcccpccccpcccp,pppccpcccppcccp,pccppppccppcccp,pcpcpccppccpccc,pppcppcpcpcpppc,ppcpppcppppcpcc,pcpcppccccccccc,pppcpcpcccpppcc,pccccpppcccpppcc,pcppcppppcccppc,pppppcp"
s = ''.maketrans("cp", ".-")
print(a.translate(s).replace(',', ' '))
ans = ".... --.. -. ..- -.-. - ..-. ----.-- -..----.--..... ---..-...--...- -.-.-.--..-.-.. --...-....-...- ---..-...--...- -..----..--...- -.-.-..--..-... ---.--.-.-.---. --.---.----.-.. -.-.--......... ---.-.-...---.. -....---...---.. -.--.----...--. -----.-"

print(Morse(ans))