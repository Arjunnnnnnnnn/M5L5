class India:
    def capital(self):
        return ('Capital of India is Delhi.')
    def language(self):
        return ('Hindi is most common language in India.')
    def type(self):
        return ('Federal and Secular.')
class N_Korea:
    def capital(self):
        return ('I do not know capital  :( ')
    def language(self):
        return ('Korean is the language.')
    def type(self):
        return ('Very dangerous.')

indian=India()
korean=N_Korea()
print(f'\tAll About North Korea\n{korean.capital()}\n{korean.language()}\n{korean.type()}')
print(f'\tAll About India\n{indian.capital()}\n{indian.language()}\n{indian.type()}')
for i in (indian,korean):
    print (i.capital())
    print (i.language())
    print (i.type())
