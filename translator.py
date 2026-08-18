def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter in "aeiouAEIOU":
            translation += 'g'
        else:
            translation += letter
    return translation

text = input("Please enter a text: ");
print(translate(text))