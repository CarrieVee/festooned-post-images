import sys,re,json,urllib.request
def sub(path,isfb,caps):
    s=open(path).read()
    for k,f,cap in caps:
        name=f+(' Facebook' if isfb else '')+'.mp4'
        if k=='gold':
            o='She Drew On The Table Reel'+(' Facebook' if isfb else '')+'.mp4'
            if name not in s:
                assert s.count('File: '+o)==1; s=s.replace('File: '+o,'File: '+name)
                s,n=re.subn(r'(\n\d+\) )SHE DREW ON THE TABLE( REEL)?\n(?=File: '+re.escape(name)+')',lambda m:m[1]+'GOLDEN HOUR TO PARTY TIME'+(m[2] or '')+'\n',s); assert n==1
        i=s.index('File: '+name); i=s.index('\n',s.index('=====',i))+1; j=s.find('\n=====',i); j=len(s) if j<0 else j
        s=s[:i]+cap+'\n'+s[j:]
        print(name,'ok')
    open(path,'w').write(s)
d=json.load(open(sys.argv[1]))
sub('Reel Captions.txt',False,[(x['k'],x['f'],x['ig']) for x in d])
sub('Facebook Reels/Facebook Reel Captions.txt',True,[(x['k'],x['f'],x['fb']) for x in d])
