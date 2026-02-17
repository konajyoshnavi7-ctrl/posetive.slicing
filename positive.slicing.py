Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #slicing
>>> j="jyoshnavi"
>>> a[0:5]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a[0:5]
NameError: name 'a' is not defined
>>> j="jyoshnavi"
>>> j[0:5]
'jyosh'
>>> j[6:9]
'avi'
>>> j[5:8]
'nav'
>>> #also we give like
>>> j[:9]
'jyoshnavi'
>>> #let us see in different ways
>>> a="simple is better than complex"
>>> a[:5]
'simpl'
>>> a[:6]
'simple'
>>> a[9:16]
' better'
>>> a[21:28]
' comple'
a[21:29]
' complex'
b="beautifull is better than ugly"
b[0:10]
'beautifull'
b[14:21]
'better '
b[26:32]
'ugly'
