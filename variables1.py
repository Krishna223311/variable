Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(5+5)
10
a=10
print(a)
10
b=20
print(b)
20
x=100
print(X)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    print(X)
NameError: name 'X' is not defined. Did you mean: 'x'?
print(x)
100
z=50
print(z)
50
#do not start with a number
5=10
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
7a=100
SyntaxError: invalid decimal literal
a6=700
print(a6)
700
a0123456789=55
print(a0123456789)
55
0=10
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a0=10
print(a0)
10
name="priya"
print(name)
priya
print("name")
name
a=pri
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a=pri
NameError: name 'pri' is not defined
a="pri"
b="ya"
print(a+b)
priya
print(a+""b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(a+"")
pri+
#special characters and underscores
@=1
SyntaxError: invalid syntax
$=2
SyntaxError: invalid syntax
^=3
SyntaxError: invalid syntax
_=5
print(_)
5
_a=10
print(_a)
10
 x=10
 
SyntaxError: unexpected indent
   v=10
   
SyntaxError: unexpected indent
#keywords
if=10
SyntaxError: invalid syntax
else=100
SyntaxError: invalid syntax
if else=10
SyntaxError: invalid syntax
#sinlge lline multiple variable
a=1,b=3
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=1;b=2
print(a+b)
3
print(a, b)
1 2
print(ab)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    print(ab)
NameError: name 'ab' is not defined. Did you mean: 'a'?
a,b=1,3
print(a,b)
1 3
a=1,2,3,4
print(a)
(1, 2, 3, 4)
a,b,c=20
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    a,b,c=20
TypeError: cannot unpack non-iterable int object
a=b=c=20
print(a)
20
print(abc)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    print(abc)
NameError: name 'abc' is not defined. Did you mean: 'abs'? Or did you forget to import 'abc'?
print(a,b,c)
20 20 20
a,b,c=1,2,3,4,5,5,6
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a,b,c=1,2,3,4,5,5,6
ValueError: too many values to unpack (expected 3, got 7)
a,b,c=1,2,3
>>> print(a)
1
>>> #spaces
>>> #spaces
>>> first name="hy"
SyntaxError: invalid syntax
>>> first_name="hy"
>>> print(first_name)
hy
>>> firstname="hy"
>>> print(firstname)
hy
>>> #fname and lname
>>> fname="pooja"
>>> lname="ch"
>>> print(fname+lname)
poojach
>>> print(fname, lname)
pooja ch
>>> print(fname+""+lname)
poojach
>>> a="hel"
>>> b="lo"
>>> print(a,b)
hel lo
>>> print(a+b)
hello
>>> #unpacking and deleting keyword
>>> a,b,c=(1,2,3)
>>> print(a,b,c)
1 2 3
>>> a=100
>>> print(a)
100
>>> print((a))
100
>>> #casesensitive
>>> Age=100
>>> print(Age)
100
>>> age=19
>>> print(age)
19
>>> AGE=20
>>> print(AGE)
20
