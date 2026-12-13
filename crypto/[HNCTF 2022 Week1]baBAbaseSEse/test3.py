import base64

s = """
BlS0*r4qV&kRo7dh=NuQ+,*0..?ijiJ5L\%>sY13yoQz?wMA6r\X\3W1bWlCTG]XM_t|U4/YUC:hpfL}<)'8n,[dPB\T=<u4K;1R,642(o{yVWWn3=v{>Yd>\,SGYOowHIFx?oZnbhy!WeXWIkR[&R*_saYcoz943\somf'rJTtkn}d|=w$Mv?87DsiMV9dyDxkWd:^$KYRm<gG;?A\DkE/X?[:sY^*yK\;T1jXf$0YkVy-oF=&x4T*<(uf$>Xj5D3s[Sb+Eake@>7;hK[jJN53Z]%v)B<U9F<&S8x1$sgC@nRr^?;u@Z\]+a\mp%tp%BpuY=#\7Kzvs?Mb0=whHN5^B5EFp2
"""

try:
	s = base64.b16deocde(s.encode()).decode()
except:
	try:
		s = base64.b32deocde(s.encode()).decode()
	except:
		try:
			s = base64.b45deocde(s.encode()).decode()
		except:
			try:
				s = base64.b58deocde(s.encode()).decode()
			except:
				try:
					s = base64.b62deocde(s.encode()).decode()
				except:
					try:
						s = base64.b64deocde(s.encode()).decode()
					except:
						try:
							s = base64.b85deocde(s.encode()).decode()
						except:
							try:
								s = base64.b91deocde(s.encode()).decode()
							except:
								print(s)
								exit(0)