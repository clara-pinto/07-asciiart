'''
Ce module permet d'encoder une chaine de caractères par une liste de tuples. 
Chaque tuple est composé d’un caractère et du nombre d’occurences consécutives de ce caractère.
Cet objectif est réalisé de manière itérative ainsi que de manière récursive.
'''

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """
    Retourne la liste de tuples encodant une chaîne de caractères passée en argument, 
    selon un algorithme itératif.

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    car = [s[0]]                      # liste de caractères rencontrés
    occ = [1]                         # liste des occurences correspondantes
    k = 1
    while k < len(s) :
        if s[k] == s[k-1] :
            occ[-1] += 1
            k += 1
        else :
            car.append(s[k])
            occ.append(1)
            k += 1
    resultat = list(zip(car,occ))
    return resultat


def artcode_r(s):
    """
    Retourne la liste de tuples encodant une chaîne de caractères passée en argument, 
    selon un algorithme récursif.

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # cas de base
    if s == "" :
        return []
    if len(s) == 1 :
        return [(s[0],1)]

    # recherche nombre de caractères identiques au premier
    k = 1
    while k < len(s) and s[k] == s[0] :
        k += 1
    return [(s[0],k)] + artcode_r(s[k:])  # appel récursif


#### Fonction principale


def main():
    '''
    Permet d'afficher la liste de tuples correspondant à une chaîne de caractères
    '''
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
