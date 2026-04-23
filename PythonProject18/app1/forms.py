from django import forms
class Res(forms.Form):
    nc=forms.CharField(max_length=10,error_messages={'max_length':'昵称不能超过10个字符'})
    username=forms.CharField(max_length=20,min_length=4,error_messages={'required':'用户名不能为空','max_length':'不能超过20位','min_length':'不能小于4位'})
    yan=forms.CharField(max_length=6,min_length=6,error_messages={'min_length':'请输入6位验证码','max_length':'请输入6位验证码','required':'请输入6位数验证码'})
    password=forms.CharField(max_length=20,min_length=6,error_messages={'max_length':'请输入不超过20位密码','min_length':'请输入大于等于6位的密码','required':'密码不能为空'})
class yy(forms.Form):
    email=forms.EmailField(error_messages={'required':'请输入邮箱以获取验证码','invalid':'邮箱格式错误'})
class bl(forms.Form):
    title = forms.CharField(max_length=10,error_messages={'required':'标题不能为空','max_length':'标题不能超过10个字'})
    cate = forms.CharField(max_length=20)
    content = forms.CharField(error_messages={'required':'不能发送空文本'})
class modify(forms.Form):
    password1=forms.CharField(error_messages={'required':'请输入原密码!'})
    password2=forms.CharField(max_length=20,min_length=6,error_messages={'required':'新密码不能为空','min_length':'新密码长度不能少于6位','max_length':'新密码长度不能大于20位'})
    code=forms.CharField(max_length=6,min_length=6,error_messages={'required':'请输入6位验证码','min_length':'请输入6位验证码','max_length':'请输入6位验证码'})