class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i = 0  # Pointeur pour 'word'
        j = 0  # Pointeur pour 'abbr'
        
        while i < len(word) and j < len(abbr):
            # Cas 1 : C'est une lettre qui correspond
            if word[i] == abbr[j]:
                i += 1
                j += 1
            
            # Cas 2 : C'est un chiffre invalide (commence par 0) ou une mauvaise lettre
            elif abbr[j] == '0' or not abbr[j].isdigit():
                return False
            
            # Cas 3 : C'est un nombre valide -> on le lit en entier et on saute
            else:
                num = 0
                while j < len(abbr) and abbr[j].isdigit():
                    num = num * 10 + int(abbr[j])
                    j += 1
                i += num  # On saute 'num' lettres dans 'word'
                
        # À la fin, les deux pointeurs doivent avoir atteint la fin exacte de leur mot
        return i == len(word) and j == len(abbr)
