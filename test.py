def Beaute():
    while True:
        reponse = input("Est ce tu es belle ? (Oui ou Non)").strip().lower()
        reponse_trie = "".join([c for c in reponse if c.isalpha()])

        if reponse_trie == "oui":
            print("\nBien sûr, tu es magnifique princesse.")
            break

        elif reponse_trie == "non":
            print(
                "\nMais non, ne te néglige pas jeune reine. Mais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reinevMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reineMais non, ne te néglige pas jeune reine."
            )
            break
        else:
            print(
                "                             Pourquoi tu veux pas répondre par oui ou non jeune rejettons ?"
            )


Beaute()
