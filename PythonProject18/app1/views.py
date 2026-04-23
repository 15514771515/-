from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from zope.interface.common.interfaces import IKeyError
from django.core.mail import send_mail,EmailMessage
from app1.models import users,blogs,comments
from .forms import Res,yy,bl,modify
import random as r
import time
import datetime as dt
# Create your :
#views here.
def add(request):
    f = bl(request.POST or None)
    if not f.is_valid():
        return render(request, 'send1.html', {'ii': f})
    tit = f.cleaned_data.get('title')
    ca = f.cleaned_data.get('cate')
    cont = f.cleaned_data.get('content')
    ti = dt.datetime.now()
    s = ti.strftime("%Y-%m-%d %H:%M:%S")
    name = users.objects.get(user_name=request.session.get('user_name'),password=request.session.get('user_password')).nnc
    blogs.objects.create(name=name,title=tit, cate=ca, content=cont,time1=s)
    if request.method == 'POST':
        return redirect('/index/')
def jin(request):
    return render(request ,'jinru.html')
def cen(request):
    if request.session.get('user_name')==None:
        return redirect('/index/')
    return render(request ,'center.html',{'zh':request.session.get('user_name'),'cn':request.session.get('nnc'),'yx':request.session.get('email')})
def pd(request):
    if request.method=="POST":
        if request.session.get('user_name')==None:
            return render(request ,'login.html',{'ms':'您尚未登陆'})
        else:
            name=request.session.get('nnc')
            title=request.POST.get('title')
            content=request.POST.get('content')
            cate=request.POST.get('cate')
            blogs.objects.filter(name=name,title=title,cate=cate,content=content).delete()
            return redirect('/index/')
def index(request):
    if request.method=="GET":
        if request.session.get('user_name')==None:
            bb = blogs.objects.all()
            return render(request,'blog.html',{'jj':bb,'msg':request.session.get('nnc')})
        title = request.POST.get('title')
        cate = request.POST.get('cate')
        content = request.POST.get('content')
        f = bl(request.POST or None)
        bb = blogs.objects.all()
        return render(request ,'blog1.html',{'jj':bb,'msg':request.session.get('nnc')})
def login(request):

    if request.method=="GET":
        nn=request.GET.get('jjj')
        return render(request ,'login.html',{'jjj':nn})
    else:
        userid=request.POST.get('userid')
        pass_word=request.POST.get('pass_word')
        if users.objects.filter(user_name=userid,password=pass_word).exists():
            name=users.objects.get(user_name=userid,password=pass_word).nnc
            mail=users.objects.get(user_name=userid,password=pass_word).email
            wo=f'{name}  登陆成功'
            request.session['user_name']=userid
            request.session['user_password']=pass_word
            request.session['nnc']=name
            request.session['email']=mail
            request.session.set_expiry(3600*12)
            bb=blogs.objects.all()
            return render(request,'blog1.html',{'dd':wo,'msg':name,'jj':bb})
        else:
            return render(request ,'login.html',{'nn':'账号或密码错误'})
def de(request):
    if request.session.get('user_name')==None:
        name1=request.GET.get('name')
        title = request.GET.get('tit')
        content = request.GET.get('conte')
        cate = request.GET.get('cat')
        time = request.GET.get('time')
        return render(request ,'deti.html',{'msg':request.session.get('nnc'),'name':name1,'title':title,'content':content,'time':time,'cate':cate})
    name1 = request.GET.get('name')
    title=request.GET.get('tit')
    content=request.GET.get('conte')
    cate=request.GET.get('cat')
    time=request.GET.get('time')
    co=comments.objects.filter(title=title,content=content,cate=cate)
    for i in co:
        if i.name==request.session.get('nnc'):
            i.del1='删除此评论'
        else:
            i.del1=''
    uu=''
    jjll=request.GET.get('jjll')
    if jjll==None:
        jjll=''
    if request.session.get('nnc')==name1:
        uu='作者'
    num=co.count()
    return render(request ,'deti1.html',{'num':num,'jjll':jjll,'uu':uu,'co':co,'time':time,'msg':request.session.get('nnc'),'name':name1,'title':title,'content':content,'cate':cate})
def sen(request):
    if request.method=="GET":
        if request.session.get('user_name')==None:
            return render(request ,'login.html',{'ms':'您还未登录'})
        return render(request ,'send1.html',{'msg':request.session.get('nnc')})
def res(request):
    if request.method=="GET":
        return render(request ,'res.html')
    else:
        code = str(r.randint(100000, 999999))
        email=request.POST.get('email')
        if email!=None:
            y=yy(request.POST or None)
            co=request.session.get('code')
            if not y.is_valid():
                return render(request, 'res.html', {'m': y})
            elif co:
                request.session.set_expiry(60)
                mm = f'验证码:{request.session.get("code")},60秒后过期,请勿泄露给他人'
                return render(request ,'res.html',{'ms':'60秒内请勿重复发送','mg':mm})
            print(code)
            request.session['code']=code
            request.session['email']=email
            request.session.set_expiry(60)
            mm=f'验证码:{request.session.get("code")},60秒后过期,请勿泄露给他人'
            return render(request ,'res.html',{'mg':mm})
        else:
            re = Res(request.POST or None)
            if not re.is_valid():
                return render(request,'res.html',{'form':re})
            else:
                if request.POST.get('yan')==request.session.get('code'):
                    if users.objects.filter(email=request.session.get('email')).exists():
                        return render(request, 'res.html', {'msg': '该邮箱已有账号'})
                    if users.objects.filter(user_name=request.POST.get('username')).exists():
                        return render(request, 'res.html', {'msg': '该账号已存在'})
                    if users.objects.filter(nnc=request.POST.get('nc')).exists():
                        return render(request, 'res.html', {'msg': '昵称已存在'})
                    users.objects.create(user_name=request.POST.get('username'),email=request.session.get('email'),password=request.POST.get('password'),nnc=request.POST.get('nc'))
                    return render(request ,'login.html',{'msg':'注册成功'})
                mm = f'验证码:{request.session.get("code")},60秒后过期,请勿泄露给他人'
                return render(request ,'res.html',{'msg':'验证码错误','mg':mm})
def logout(request):
    if request.method=='POST':
        request.session.clear()
        return redirect('/index/')
    else:
        return redirect('/index/')
def modify(request):
    if request.method=="GET":
        if request.session.get('user_name')==None:
            return redirect('/index/')
        return render(request ,'email.html',{'msg':request.session.get('nnc')})
    else:
        email=request.POST.get('email')
        if email!=request.session.get('email'):
            return render(request,'email.html',{'msg':request.session.get('nnc'),'ee':'邮箱号错误'})
        else:
            if request.session.get('code')==None:
                code1=r.randint(100000,999999)
                t1=time.time()
                request.session['time']=t1
                request.session['code']=code1
                if time.time() - request.session.get('time') > 60:
                    request.session.pop('code')
                    request.session.pop('time')
                return render(request,'modify.html',{'msg':request.session.get('nnc'),'code':request.session.get('code')})
            else:
                return render(request ,'modify.html',{'msg':request.session.get('nnc'),'code':request.session.get('code'),'oo':'请不要在60秒内重复发送'})
def gb(request):
    if request.method=="GET":
        return redirect('/index/')
    else:
        code3=request.POST.get('code')
        password1=request.POST.get('password1')
        password2=request.POST.get('password2')
        if password1==request.session.get('user_password') and code3==str(request.session.get('code')):
            iioo=users.objects.get(email=request.session.get('email'))
            iioo.password=password2
            iioo.save()
            request.session.clear()
            return render(request,'login.html',{'hhh':'修改成功,请重新登录'})
        else:
            print(password1==request.session.get('user_password'))
            print(request.session.get('code'))
            print(request.session.get('user_password'))
            return render(request,'modify.html',{'msg':request.session.get('nnc'),'code':request.session.get('code'),'yyy':'原密码或验证码错误'})

def comment(request):
    if request.method=="POST":
        title=request.POST.get('title')
        content=request.POST.get('content')
        cate=request.POST.get('cate')
        comment=request.POST.get('comment')
        name=request.session.get('nnc')
        name1=request.POST.get('name')
        time=dt.datetime.now()
        time1=request.POST.get('time')
        jjll='请勿发送空评论'
        if comment!='':
            jjll=''
            comments.objects.create(title=title,name=name,time=time,content=content,cate=cate,comm=comment)
        return redirect(f'/det/?name={name1}&time={time1}&conte={content}&tit={title}&cat={cate}&jjll={jjll}&')
    else:
        if request.session.get('user_name')==None:
            return redirect('/index/')
        time1=request.GET.get('time')
        name1=request.GET.get('name')
        comment=request.GET.get('comment')
        content=request.GET.get('content')
        title=request.GET.get('title')
        cate=request.GET.get('cate')
        comments.objects.filter(name=name1,comm=comment).delete()
        return redirect(f'/det/?name={name1}&time={time1}&conte={content}&tit={title}&cat={cate}&')

def zx(request):
    if request.method=="GET":
        if request.session.get('user_name')==None:
            return redirect('/index/')
        return render(request,'email1.html',{'msg':request.session.get('nnc')})
    else:
        if request.POST.get('email')==request.session.get('email'):
            if request.session.get('code')==None:
                code=r.randint(100000,999999)
                request.session['code']=code
                t1=time.time()
                request.session['time']=t1
                if time.time() - request.session.get('time') > 60:
                    request.session.pop('code')
                    request.session.pop('time')
                return render(request,'zx.html',{'msg':request.session.get('nnc'),'code':code})
            else:
                if time.time() - request.session.get('time') > 60:
                    request.session.pop('code')
                    request.session.pop('time')
                return render(request,'email1.html',{'ms':'请勿在60秒内重复发送'})
        else:
            return render(request,'email1.html',{'msg':request.session.get('nnc'),'ms':'邮箱号错误'})
def zx2(request):
    if request.method=="POST":
        if request.session.get('code')==None:
            return render(request,'zx.html',{'yt':'账号或密码或验证码错误','code':request.session.get('code')})
        else:
            if time.time() - request.session.get('time') > 60:
                request.session.pop('code')
                request.session.pop('time')
        userid=request.POST.get('userid')
        password=request.POST.get('pass_word')
        code=request.POST.get('code')
        if userid==request.session.get('user_name') and password==request.session.get('user_password') and code==str(request.session.get('code')):
            users.objects.filter(user_name=userid).delete()
            request.session.clear()
            bb=blogs.objects.all()
            return render(request,'blog.html',{'jj':bb,'msg':request.session.get('nnc'),'lf':'账号注销成功'})
        else:
            print("dadadada")
            print(userid==request.session.get('user_name'))
            print(request.session.get('code'))
            print(password==request.session.get('user_password'))
            print(password)
            print(request.session.get('user_password'))
            return render(request,'zx.html',{'yt':'账号或密码或验证码错误','code':request.session.get('code')})







