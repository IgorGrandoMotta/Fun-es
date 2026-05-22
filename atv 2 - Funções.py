def e_palindromo(string):
    string = string.lower().replace(" ", "")
    return string == string[::-1]